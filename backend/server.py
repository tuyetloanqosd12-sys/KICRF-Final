from fastapi import FastAPI, APIRouter, HTTPException, status
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from typing import List
from datetime import datetime

# Import models
from models import (
    RegistrationCreate, Registration,
    NewsletterSubscribe, NewsletterSubscription,
    Speaker, SpeakerCreate, Partner, PartnerCreate,
    MediaPartner, MediaPartnerCreate,
    ScheduleItem, ScheduleItemCreate, EventStats,
    ContactMessage, ContactMessageDB,
    SiteSettings, SiteSettingsUpdate
)

# Import admin routes
from admin_routes import admin_router
from upload_routes import upload_router
from analytics_routes import router as analytics_router

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Collections
registrations_collection = db.registrations
newsletter_collection = db.newsletter
speakers_collection = db.speakers
partners_collection = db.partners
media_partners_collection = db.media_partners
schedule_collection = db.schedule
contacts_collection = db.contacts
settings_collection = db.settings

# Create the main app without a prefix
app = FastAPI(
    title="KICRF Crypto Track API",
    description="API для Київського Міжнародного Форуму з Кіберстійкості - Crypto Track",
    version="1.0.0"
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ====================
# REGISTRATION ENDPOINTS
# ====================

@api_router.post("/register", response_model=Registration, status_code=status.HTTP_201_CREATED)
async def register_for_event(registration: RegistrationCreate):
    """Реєстрація на подію"""
    try:
        # Check if email already registered
        existing = await registrations_collection.find_one({"email": registration.email})
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ця email адреса вже зареєстрована"
            )
        
        # Create registration object
        reg_obj = Registration(**registration.model_dump())
        
        # Convert to dict and serialize datetime
        doc = reg_obj.model_dump()
        doc['registered_at'] = doc['registered_at'].isoformat()
        
        # Insert to MongoDB
        await registrations_collection.insert_one(doc)
        
        logger.info(f"New registration: {registration.email}")
        return reg_obj
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при реєстрації"
        )


@api_router.get("/registrations", response_model=List[Registration])
async def get_registrations(limit: int = 100, skip: int = 0):
    """Отримати всі реєстрації (admin endpoint)"""
    try:
        registrations = await registrations_collection.find({}, {"_id": 0}).skip(skip).limit(limit).to_list(limit)
        
        # Convert ISO string timestamps back to datetime
        for reg in registrations:
            if isinstance(reg.get('registered_at'), str):
                reg['registered_at'] = datetime.fromisoformat(reg['registered_at'])
        
        return registrations
    except Exception as e:
        logger.error(f"Error fetching registrations: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні реєстрацій"
        )


# ====================
# NEWSLETTER ENDPOINTS
# ====================

@api_router.post("/newsletter/subscribe", response_model=NewsletterSubscription, status_code=status.HTTP_201_CREATED)
async def subscribe_to_newsletter(subscription: NewsletterSubscribe):
    """Підписка на розсилку"""
    try:
        # Check if already subscribed
        existing = await newsletter_collection.find_one({"email": subscription.email, "is_active": True})
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ця email адреса вже підписана на розсилку"
            )
        
        # Create subscription
        sub_obj = NewsletterSubscription(email=subscription.email)
        
        # Convert to dict and serialize datetime
        doc = sub_obj.model_dump()
        doc['subscribed_at'] = doc['subscribed_at'].isoformat()
        
        # Insert to MongoDB
        await newsletter_collection.insert_one(doc)
        
        logger.info(f"New newsletter subscription: {subscription.email}")
        return sub_obj
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Newsletter subscription error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при підписці на розсилку"
        )


# ====================
# SPEAKERS ENDPOINTS
# ====================

@api_router.get("/speakers", response_model=List[Speaker])
async def get_speakers():
    """Отримати всіх спікерів"""
    try:
        speakers = await speakers_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
        return speakers
    except Exception as e:
        logger.error(f"Error fetching speakers: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні спікерів"
        )


@api_router.get("/speakers/{speaker_id}", response_model=Speaker)
async def get_speaker(speaker_id: str):
    """Отримати спікера за ID"""
    try:
        speaker = await speakers_collection.find_one({"id": speaker_id}, {"_id": 0})
        if not speaker:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Спікера не знайдено"
            )
        return speaker
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching speaker: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні спікера"
        )


# ====================
# PARTNERS ENDPOINTS
# ====================

@api_router.get("/partners", response_model=List[Partner])
async def get_partners():
    """Отримати всіх партнерів"""
    try:
        partners = await partners_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
        return partners
    except Exception as e:
        logger.error(f"Error fetching partners: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні партнерів"
        )


# ====================
# MEDIA PARTNERS ENDPOINTS
# ====================

@api_router.get("/media-partners", response_model=List[MediaPartner])
async def get_media_partners():
    """Отримати всіх медіа-партнерів"""
    try:
        media_partners = await media_partners_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
        return media_partners
    except Exception as e:
        logger.error(f"Error fetching media partners: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні медіа-партнерів"
        )


# ====================
# SCHEDULE ENDPOINTS
# ====================

@api_router.get("/schedule", response_model=List[ScheduleItem])
async def get_schedule():
    """Отримати програму події"""
    try:
        schedule = await schedule_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
        return schedule
    except Exception as e:
        logger.error(f"Error fetching schedule: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні програми"
        )


# ====================
# STATS ENDPOINTS
# ====================

@api_router.get("/stats", response_model=EventStats)
async def get_event_stats():
    """Отримати статистику події"""
    try:
        # Total registrations
        total_regs = await registrations_collection.count_documents({})
        
        # Registrations by status
        pending = await registrations_collection.count_documents({"status": "pending"})
        approved = await registrations_collection.count_documents({"status": "approved"})
        
        # Newsletter subscribers
        subscribers = await newsletter_collection.count_documents({"is_active": True})
        
        # Top companies (most registrations)
        pipeline = [
            {"$group": {"_id": "$company", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}},
            {"$limit": 5}
        ]
        top_companies_cursor = registrations_collection.aggregate(pipeline)
        top_companies = await top_companies_cursor.to_list(5)
        
        # Format top companies
        top_companies_formatted = [
            {"company": item["_id"], "registrations": item["count"]}
            for item in top_companies
        ]
        
        stats = EventStats(
            total_registrations=total_regs,
            pending_registrations=pending,
            approved_registrations=approved,
            newsletter_subscribers=subscribers,
            top_companies=top_companies_formatted
        )
        
        return stats
        
    except Exception as e:
        logger.error(f"Error fetching stats: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при отриманні статистики"
        )


# ====================
# CONTACT ENDPOINTS
# ====================

@api_router.post("/contact", response_model=ContactMessageDB, status_code=status.HTTP_201_CREATED)
async def send_contact_message(message: ContactMessage):
    """Відправити контактне повідомлення"""
    try:
        # Create message object
        msg_obj = ContactMessageDB(**message.model_dump())
        
        # Convert to dict and serialize datetime
        doc = msg_obj.model_dump()
        doc['created_at'] = doc['created_at'].isoformat()
        
        # Insert to MongoDB
        await contacts_collection.insert_one(doc)
        
        logger.info(f"New contact message from: {message.email}")
        return msg_obj
        
    except Exception as e:
        logger.error(f"Contact message error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Помилка при відправці повідомлення"
        )


# ====================
# SITE SETTINGS ENDPOINTS
# ====================

@api_router.get("/settings", response_model=SiteSettings)
async def get_site_settings():
    """Отримати налаштування сайту"""
    settings = await settings_collection.find_one({"id": "site_settings"}, {"_id": 0})
    if not settings:
        # Create default settings
        default_settings = SiteSettings()
        await settings_collection.insert_one(default_settings.model_dump())
        return default_settings
    return SiteSettings(**settings)


# ====================
# HEALTH CHECK
# ====================

@api_router.get("/health")
async def health_check():
    """Перевірка здоров'я API"""
    try:
        # Test MongoDB connection
        await db.command('ping')
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "status": "unhealthy",
                "database": "disconnected",
                "error": str(e)
            }
        )


# ====================
# ROOT ENDPOINT
# ====================

@api_router.get("/")
async def root():
    return {
        "message": "KICRF Crypto Track API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }


# Include the router in the main app
app.include_router(api_router)
app.include_router(admin_router)
app.include_router(upload_router)
app.include_router(analytics_router, prefix="/api", tags=["analytics"])

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)


# ====================
# SHUTDOWN EVENT
# ====================

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
    logger.info("MongoDB connection closed")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
