from fastapi import APIRouter, HTTPException, Depends, Request
from typing import List, Optional
from datetime import datetime, timedelta, timezone
from motor.motor_asyncio import AsyncIOMotorDatabase
from models import AnalyticsEvent, AnalyticsEventCreate, AnalyticsSummary
from collections import defaultdict, Counter
import httpx

router = APIRouter()

# Helper function to categorize traffic source
def categorize_traffic_source(referrer: str):
    """Categorize traffic source from referrer URL"""
    if not referrer or referrer == '':
        return {
            "source": "Direct",
            "category": "direct",
            "platform": None
        }
    
    url = referrer.lower()
    
    # Search Engines
    search_engines = {
        'google': {'name': 'Google', 'category': 'search'},
        'bing': {'name': 'Bing', 'category': 'search'},
        'yahoo': {'name': 'Yahoo', 'category': 'search'},
        'duckduckgo': {'name': 'DuckDuckGo', 'category': 'search'},
        'yandex': {'name': 'Yandex', 'category': 'search'},
        'baidu': {'name': 'Baidu', 'category': 'search'},
        'ask.com': {'name': 'Ask', 'category': 'search'},
        'aol': {'name': 'AOL', 'category': 'search'},
        'ecosia': {'name': 'Ecosia', 'category': 'search'}
    }
    
    # Social Media Platforms
    social_media = {
        'facebook.com': {'name': 'Facebook', 'category': 'social'},
        'fb.com': {'name': 'Facebook', 'category': 'social'},
        'twitter.com': {'name': 'Twitter/X', 'category': 'social'},
        'x.com': {'name': 'Twitter/X', 'category': 'social'},
        't.co': {'name': 'Twitter/X', 'category': 'social'},
        'instagram.com': {'name': 'Instagram', 'category': 'social'},
        'linkedin.com': {'name': 'LinkedIn', 'category': 'social'},
        'lnkd.in': {'name': 'LinkedIn', 'category': 'social'},
        'tiktok.com': {'name': 'TikTok', 'category': 'social'},
        'youtube.com': {'name': 'YouTube', 'category': 'social'},
        'youtu.be': {'name': 'YouTube', 'category': 'social'},
        'reddit.com': {'name': 'Reddit', 'category': 'social'},
        'pinterest.com': {'name': 'Pinterest', 'category': 'social'},
        'snapchat.com': {'name': 'Snapchat', 'category': 'social'},
        'telegram': {'name': 'Telegram', 'category': 'social'},
        't.me': {'name': 'Telegram', 'category': 'social'},
        'whatsapp': {'name': 'WhatsApp', 'category': 'social'},
        'discord': {'name': 'Discord', 'category': 'social'},
        'vk.com': {'name': 'VK', 'category': 'social'},
        'wechat': {'name': 'WeChat', 'category': 'social'}
    }
    
    # Check search engines
    for key, value in search_engines.items():
        if key in url:
            return {
                "source": value['name'],
                "category": value['category'],
                "platform": key
            }
    
    # Check social media
    for key, value in social_media.items():
        if key in url:
            return {
                "source": value['name'],
                "category": value['category'],
                "platform": key
            }
    
    # Other external sites
    try:
        from urllib.parse import urlparse
        hostname = urlparse(referrer).hostname
        return {
            "source": hostname,
            "category": "referral",
            "platform": hostname
        }
    except Exception:
        return {
            "source": "Unknown",
            "category": "unknown",
            "platform": None
        }

# Helper function to get geolocation from IP
async def get_geolocation(ip: str):
    """Get country and city from IP address using ip-api.com"""
    try:
        # Skip local/private IPs
        if ip in ["127.0.0.1", "localhost", "unknown"] or ip.startswith("192.168.") or ip.startswith("10."):
            return {"country": None, "city": None}
        
        async with httpx.AsyncClient(timeout=2.0) as client:
            response = await client.get(f"http://ip-api.com/json/{ip}")
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    return {
                        "country": data.get("country"),
                        "city": data.get("city")
                    }
    except Exception as e:
        print(f"Geolocation error for {ip}: {str(e)}")
    
    return {"country": None, "city": None}

# Database dependency
def get_db():
    from server import db
    return db

@router.post("/analytics/track", status_code=201)
async def track_event(
    event: AnalyticsEventCreate,
    request: Request,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Track analytics event"""
    try:
        # Get client IP for session tracking
        client_ip = request.client.host if request.client else "unknown"
        
        # Get geolocation from IP
        geo_info = await get_geolocation(client_ip)
        
        # Categorize traffic source
        traffic_info = categorize_traffic_source(event.referrer or '')
        
        # Merge metadata with geolocation and traffic source
        metadata = event.metadata or {}
        if geo_info["country"]:
            metadata["country"] = geo_info["country"]
        if geo_info["city"]:
            metadata["city"] = geo_info["city"]
        
        # Add traffic source info to metadata if not already present
        if "traffic_source" not in metadata:
            metadata["traffic_source"] = traffic_info["source"]
        if "traffic_category" not in metadata:
            metadata["traffic_category"] = traffic_info["category"]
        if "traffic_platform" not in metadata:
            metadata["traffic_platform"] = traffic_info["platform"]
        
        # Create event document
        event_doc = {
            **event.model_dump(exclude={"metadata"}),
            "metadata": metadata,
            "timestamp": datetime.now(timezone.utc),
            "client_ip": client_ip
        }
        
        # Insert into database
        result = await db.analytics_events.insert_one(event_doc)
        
        return {
            "status": "success",
            "event_id": str(result.inserted_id)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error tracking event: {str(e)}")

@router.get("/analytics/summary")
async def get_analytics_summary(
    days: int = 30,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Get analytics summary for specified period"""
    try:
        # Calculate date range
        end_date = datetime.now(timezone.utc)
        start_date = end_date - timedelta(days=days)
        
        # Fetch all events in date range
        cursor = db.analytics_events.find({
            "timestamp": {"$gte": start_date, "$lte": end_date}
        })
        events = await cursor.to_list(length=None)
        
        if not events:
            return {
                "period_days": days,
                "total_page_views": 0,
                "unique_sessions": 0,
                "total_button_clicks": 0,
                "speaker_registrations": 0,
                "participant_registrations": 0,
                "conversion_rate": 0.0,
                "avg_time_on_site": 0.0,
                "top_referrers": [],
                "button_clicks_breakdown": {},
                "page_views_by_hour": []
            }
        
        # Calculate metrics
        page_views = [e for e in events if e.get("event_type") == "page_view"]
        button_clicks = [e for e in events if e.get("event_type") == "button_click"]
        sessions = set(e.get("session_id") for e in events if e.get("session_id"))
        
        # Button clicks breakdown
        button_clicks_counter = Counter()
        speaker_regs = 0
        participant_regs = 0
        
        for click in button_clicks:
            event_name = click.get("event_name", "unknown")
            button_clicks_counter[event_name] += 1
            
            # Track registrations
            if "speaker" in event_name.lower() or "спікер" in event_name.lower():
                speaker_regs += 1
            elif "participant" in event_name.lower() or "учасник" in event_name.lower():
                participant_regs += 1
        
        # Conversion rate (registrations / page views)
        total_registrations = speaker_regs + participant_regs
        conversion_rate = (total_registrations / len(page_views) * 100) if page_views else 0.0
        
        # Top referrers
        referrers = [e.get("referrer") for e in events if e.get("referrer") and e.get("referrer") != ""]
        referrer_counter = Counter(referrers)
        top_referrers = [
            {"referrer": ref, "count": count} 
            for ref, count in referrer_counter.most_common(10)
        ]
        
        # Average time on site (from metadata)
        time_on_site_events = [
            e for e in events 
            if e.get("event_type") == "time_on_page" and e.get("metadata", {}).get("duration")
        ]
        avg_time = 0.0
        if time_on_site_events:
            total_time = sum(e.get("metadata", {}).get("duration", 0) for e in time_on_site_events)
            avg_time = total_time / len(time_on_site_events)
        
        # Page views by hour
        hourly_views = defaultdict(int)
        for view in page_views:
            hour = view.get("timestamp").hour if view.get("timestamp") else 0
            hourly_views[hour] += 1
        
        page_views_by_hour = [
            {"hour": hour, "views": count}
            for hour, count in sorted(hourly_views.items())
        ]
        
        # NEW METRICS
        
        # 1. Returning vs New visitors
        # Track visitors by unique identifier (could be session_id or custom user_id)
        visitor_sessions = {}
        for event in events:
            session_id = event.get("session_id")
            if session_id:
                if session_id not in visitor_sessions:
                    visitor_sessions[session_id] = []
                visitor_sessions[session_id].append(event.get("timestamp"))
        
        # Count sessions with multiple visits
        returning_visitors = 0
        new_visitors = 0
        bounced_sessions = 0  # Sessions with only 1 page view
        
        for session_id, timestamps in visitor_sessions.items():
            # Check if there are events from different days
            dates = set(ts.date() for ts in timestamps if ts)
            if len(dates) > 1:
                returning_visitors += 1
            else:
                new_visitors += 1
            
            # Count bounce: session with only 1 event
            if len(timestamps) == 1:
                bounced_sessions += 1
        
        # 2. User Journey (most common paths)
        user_journeys = defaultdict(lambda: defaultdict(int))
        for session_id, session_events in visitor_sessions.items():
            session_pages = [
                e.get("page_url", "").split("?")[0].split("#")[0] 
                for e in events 
                if e.get("session_id") == session_id and e.get("event_type") == "page_view"
            ]
            session_pages.sort(key=lambda x: next(
                (e.get("timestamp") for e in events if e.get("page_url", "").startswith(x)), 
                datetime.min
            ))
            
            # Create journey path
            if len(session_pages) > 1:
                for i in range(len(session_pages) - 1):
                    from_page = session_pages[i].split("/")[-1] or "home"
                    to_page = session_pages[i + 1].split("/")[-1] or "home"
                    user_journeys[from_page][to_page] += 1
        
        # Convert to list
        journey_paths = []
        for from_page, destinations in user_journeys.items():
            for to_page, count in destinations.items():
                journey_paths.append({
                    "from": from_page,
                    "to": to_page,
                    "count": count
                })
        journey_paths.sort(key=lambda x: x["count"], reverse=True)
        
        # 3. Exit pages (last page viewed in session)
        exit_pages = defaultdict(int)
        for session_id in visitor_sessions.keys():
            session_events = [e for e in events if e.get("session_id") == session_id]
            session_events.sort(key=lambda x: x.get("timestamp", datetime.min))
            if session_events:
                last_event = session_events[-1]
                if last_event.get("event_type") == "page_view":
                    page = last_event.get("page_url", "").split("?")[0].split("#")[0]
                    page_name = page.split("/")[-1] or "home"
                    exit_pages[page_name] += 1
        
        exit_pages_list = [
            {"page": page, "exits": count}
            for page, count in sorted(exit_pages.items(), key=lambda x: x[1], reverse=True)
        ]
        
        # 4. Device types (Desktop/Mobile/Tablet)
        device_types = defaultdict(int)
        for event in events:
            user_agent = (event.get("user_agent") or "").lower()
            if "mobile" in user_agent or "android" in user_agent or "iphone" in user_agent:
                device_types["Mobile"] += 1
            elif "tablet" in user_agent or "ipad" in user_agent:
                device_types["Tablet"] += 1
            else:
                device_types["Desktop"] += 1
        
        device_breakdown = [
            {"device": device, "count": count}
            for device, count in device_types.items()
        ]
        
        # 5. Conversion Funnel
        funnel_steps = {
            "1_page_view": len(page_views),
            "2_scrolled_50": len([e for e in events if e.get("event_type") == "scroll" and e.get("metadata", {}).get("scroll_depth", 0) >= 50]),
            "3_clicked_button": len(button_clicks),
            "4_registered": total_registrations
        }
        
        funnel_data = []
        prev_count = funnel_steps["1_page_view"]
        for step, count in funnel_steps.items():
            step_name = step.split("_", 1)[1].replace("_", " ").title()
            drop_off = ((prev_count - count) / prev_count * 100) if prev_count > 0 else 0
            funnel_data.append({
                "step": step_name,
                "count": count,
                "drop_off_rate": round(drop_off, 2),
                "conversion_rate": round((count / funnel_steps["1_page_view"] * 100) if funnel_steps["1_page_view"] > 0 else 0, 2)
            })
            prev_count = count
        
        # 6. Geographic data - COUNT UNIQUE VISITORS, NOT EVENTS!
        # Use session_id to track unique visitors
        unique_visitors_by_country = defaultdict(set)  # country -> set of session_ids
        unique_visitors_by_city = defaultdict(set)  # city -> set of session_ids
        
        for event in events:
            session_id = event.get("session_id")
            if not session_id:
                continue
                
            # Try to get country from metadata if available
            country = event.get("metadata", {}).get("country")
            city = event.get("metadata", {}).get("city")
            
            # Only add if we have real country data (skip Unknown/None)
            if country and country not in ["Unknown", "None", ""]:
                unique_visitors_by_country[country].add(session_id)
                if city and city not in ["Unknown", "None", ""]:
                    unique_visitors_by_city[city].add(session_id)
        
        # Convert sets to counts
        countries_list = [
            {"country": country, "visitors": len(sessions_set)}
            for country, sessions_set in sorted(
                unique_visitors_by_country.items(), 
                key=lambda x: len(x[1]), 
                reverse=True
            )
        ]
        
        cities_list = [
            {"city": city, "visitors": len(sessions_set)}
            for city, sessions_set in sorted(
                unique_visitors_by_city.items(), 
                key=lambda x: len(x[1]), 
                reverse=True
            )[:10]
        ]
        
        # 7. Traffic Sources by Category (Search, Social, Direct, Referral)
        # Track unique sessions per traffic source
        unique_sessions_by_category = defaultdict(set)
        unique_sessions_by_source = defaultdict(set)
        
        for event in events:
            session_id = event.get("session_id")
            if not session_id:
                continue
            
            metadata = event.get("metadata", {})
            category = metadata.get("traffic_category", "")
            source = metadata.get("traffic_source", "")
            
            # Only count if we have real data (skip unknown/empty)
            if category and category not in ["unknown", "Unknown", ""]:
                unique_sessions_by_category[category].add(session_id)
            if source and source not in ["Unknown", "unknown", ""]:
                unique_sessions_by_source[source].add(session_id)
        
        # Convert to lists with counts (filter out unknown)
        traffic_by_category = [
            {
                "category": category.title(),
                "sessions": len(sessions_set),
                "percentage": round((len(sessions_set) / len(sessions) * 100) if sessions else 0, 2)
            }
            for category, sessions_set in sorted(
                unique_sessions_by_category.items(),
                key=lambda x: len(x[1]),
                reverse=True
            )
        ]
        
        traffic_by_source = [
            {
                "source": source,
                "sessions": len(sessions_set),
                "percentage": round((len(sessions_set) / len(sessions) * 100) if sessions else 0, 2)
            }
            for source, sessions_set in sorted(
                unique_sessions_by_source.items(),
                key=lambda x: len(x[1]),
                reverse=True
            )[:15]  # Top 15 sources
        ]
        
        return {
            "period_days": days,
            "date_range": {
                "start": start_date.isoformat(),
                "end": end_date.isoformat()
            },
            "total_page_views": len(page_views),
            "unique_sessions": len(sessions),
            "unique_visitors": len(sessions),  # Added: same as unique_sessions
            "total_button_clicks": len(button_clicks),
            "speaker_registrations": speaker_regs,
            "participant_registrations": participant_regs,
            "total_registrations": total_registrations,
            "conversion_rate": round(conversion_rate, 2),
            "bounce_rate": round((bounced_sessions / len(sessions) * 100) if sessions else 0, 2),  # Added bounce rate
            "avg_time_on_site": round(avg_time, 2),
            "top_referrers": top_referrers,
            "button_clicks_breakdown": dict(button_clicks_counter),
            "page_views_by_hour": page_views_by_hour,
            # NEW METRICS
            "returning_visitors": returning_visitors,
            "new_visitors": new_visitors,
            "visitor_type_ratio": {
                "returning": round((returning_visitors / len(sessions) * 100) if sessions else 0, 2),
                "new": round((new_visitors / len(sessions) * 100) if sessions else 0, 2)
            },
            "user_journey": journey_paths[:20],  # Top 20 paths
            "exit_pages": exit_pages_list,
            "device_breakdown": device_breakdown,
            "conversion_funnel": funnel_data,
            "countries": countries_list,
            "cities": cities_list,
            # NEW: Traffic source analysis
            "traffic_by_category": traffic_by_category,
            "traffic_by_source": traffic_by_source
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting analytics: {str(e)}")

@router.get("/analytics/events")
async def get_events(
    event_type: Optional[str] = None,
    limit: int = 100,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Get recent analytics events"""
    try:
        query = {}
        if event_type:
            query["event_type"] = event_type
        
        cursor = db.analytics_events.find(query).sort("timestamp", -1).limit(limit)
        events = await cursor.to_list(length=limit)
        
        # Convert ObjectId to string
        for event in events:
            event["_id"] = str(event["_id"])
            if event.get("timestamp"):
                event["timestamp"] = event["timestamp"].isoformat()
        
        return events
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error getting events: {str(e)}")

@router.delete("/analytics/events")
async def clear_analytics(
    days: Optional[int] = None,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Clear analytics events older than specified days"""
    try:
        query = {}
        if days:
            cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
            query["timestamp"] = {"$lt": cutoff_date}
        
        result = await db.analytics_events.delete_many(query)
        
        return {
            "status": "success",
            "deleted_count": result.deleted_count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error clearing analytics: {str(e)}")
