from fastapi import APIRouter, HTTPException, Header, status, Depends
from typing import List, Optional
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

from models import (
    Speaker, SpeakerCreate,
    Partner, PartnerCreate,
    MediaPartner, MediaPartnerCreate,
    ScheduleItem, ScheduleItemCreate,
    SiteSettings, SiteSettingsUpdate
)

# Admin router
admin_router = APIRouter(prefix="/api/admin", tags=["Admin"])

# Simple token authentication  
_admin_token = os.environ.get('ADMIN_TOKEN')
ADMIN_TOKEN = _admin_token if _admin_token is not None else 'kicrf_admin_2026_secure_token'

import logging
logger = logging.getLogger(__name__)
logger.info(f"Admin token loaded: {ADMIN_TOKEN[:10]}... (length: {len(ADMIN_TOKEN)})")

def get_db_collections():
    """Get database collections from server.py"""
    from server import speakers_collection, partners_collection, media_partners_collection, schedule_collection, settings_collection
    return speakers_collection, partners_collection, media_partners_collection, schedule_collection, settings_collection

def verify_admin_token(authorization: Optional[str] = Header(None)):
    """Verify admin token - improved version with logging"""
    logger.info(f"Authorization attempt - Header present: {authorization is not None}")
    
    if not authorization:
        logger.warning("Authorization header missing")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing"
        )
    
    logger.info(f"Authorization header: {authorization[:20]}...")
    
    # Extract token - support both "Bearer TOKEN" and just "TOKEN"
    token = authorization
    if authorization.startswith("Bearer "):
        token = authorization.replace("Bearer ", "")
    elif authorization.startswith("bearer "):
        token = authorization.replace("bearer ", "")
    
    token = token.strip()
    
    logger.info(f"Extracted token: {token[:10]}... (length: {len(token)})")
    logger.info(f"Expected token: {ADMIN_TOKEN[:10]}... (length: {len(ADMIN_TOKEN)})")
    logger.info(f"Tokens match: {token == ADMIN_TOKEN}")
    
    if token != ADMIN_TOKEN:
        logger.warning(f"Token mismatch! Received: '{token}', Expected: '{ADMIN_TOKEN}'")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin token"
        )
    
    logger.info("Token verification successful")
    return True


# ====================
# SPEAKERS ADMIN ENDPOINTS
# ====================

@admin_router.post("/speakers", response_model=Speaker, status_code=status.HTTP_201_CREATED)
async def create_speaker(speaker: SpeakerCreate, _: bool = Depends(verify_admin_token)):
    """Create a new speaker"""
    speakers_collection, _, _, _, _ = get_db_collections()
    
    speaker_obj = Speaker(**speaker.model_dump())
    doc = speaker_obj.model_dump()
    
    await speakers_collection.insert_one(doc)
    return speaker_obj


@admin_router.get("/speakers", response_model=List[Speaker])
async def get_all_speakers_admin(_: bool = Depends(verify_admin_token)):
    """Get all speakers (admin view)"""
    speakers_collection, _, _, _, _ = get_db_collections()
    
    speakers = await speakers_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return speakers


@admin_router.put("/speakers/{speaker_id}", response_model=Speaker)
async def update_speaker(speaker_id: str, speaker: SpeakerCreate, _: bool = Depends(verify_admin_token)):
    """Update a speaker"""
    speakers_collection, _, _, _, _ = get_db_collections()
    
    existing = await speakers_collection.find_one({"id": speaker_id}, {"_id": 0})
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Speaker not found"
        )
    
    update_data = speaker.model_dump()
    await speakers_collection.update_one({"id": speaker_id}, {"$set": update_data})
    
    updated = await speakers_collection.find_one({"id": speaker_id}, {"_id": 0})
    return Speaker(**updated)


@admin_router.delete("/speakers/{speaker_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_speaker(speaker_id: str, _: bool = Depends(verify_admin_token)):
    """Delete a speaker"""
    speakers_collection, _, _, _, _ = get_db_collections()
    
    result = await speakers_collection.delete_one({"id": speaker_id})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Speaker not found"
        )
    
    return None


# ====================
# PARTNERS ADMIN ENDPOINTS
# ====================

@admin_router.post("/partners", response_model=Partner, status_code=status.HTTP_201_CREATED)
async def create_partner(partner: PartnerCreate, _: bool = Depends(verify_admin_token)):
    """Create a new partner"""
    _, partners_collection, _, _, _ = get_db_collections()
    
    partner_obj = Partner(**partner.model_dump())
    doc = partner_obj.model_dump()
    
    await partners_collection.insert_one(doc)
    return partner_obj


@admin_router.get("/partners", response_model=List[Partner])
async def get_all_partners_admin(_: bool = Depends(verify_admin_token)):
    """Get all partners (admin view)"""
    _, partners_collection, _, _, _ = get_db_collections()
    
    partners = await partners_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return partners


@admin_router.put("/partners/{partner_id}", response_model=Partner)
async def update_partner(partner_id: str, partner: PartnerCreate, _: bool = Depends(verify_admin_token)):
    """Update a partner"""
    _, partners_collection, _, _, _ = get_db_collections()
    
    existing = await partners_collection.find_one({"id": partner_id}, {"_id": 0})
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Partner not found"
        )
    
    update_data = partner.model_dump()
    await partners_collection.update_one({"id": partner_id}, {"$set": update_data})
    
    updated = await partners_collection.find_one({"id": partner_id}, {"_id": 0})
    return Partner(**updated)


@admin_router.delete("/partners/{partner_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_partner(partner_id: str, _: bool = Depends(verify_admin_token)):
    """Delete a partner"""
    _, partners_collection, _, _, _ = get_db_collections()
    
    result = await partners_collection.delete_one({"id": partner_id})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Partner not found"
        )
    
    return None


# ====================
# MEDIA PARTNERS ADMIN ENDPOINTS
# ====================

@admin_router.post("/media-partners", response_model=MediaPartner, status_code=status.HTTP_201_CREATED)
async def create_media_partner(media_partner: MediaPartnerCreate, _: bool = Depends(verify_admin_token)):
    """Create a new media partner"""
    _, _, media_partners_collection, _, _ = get_db_collections()
    
    media_partner_obj = MediaPartner(**media_partner.model_dump())
    doc = media_partner_obj.model_dump()
    
    await media_partners_collection.insert_one(doc)
    return media_partner_obj


@admin_router.get("/media-partners", response_model=List[MediaPartner])
async def get_all_media_partners_admin(_: bool = Depends(verify_admin_token)):
    """Get all media partners (admin view)"""
    _, _, media_partners_collection, _, _ = get_db_collections()
    
    media_partners = await media_partners_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return media_partners


@admin_router.put("/media-partners/{media_partner_id}", response_model=MediaPartner)
async def update_media_partner(media_partner_id: str, media_partner: MediaPartnerCreate, _: bool = Depends(verify_admin_token)):
    """Update a media partner"""
    _, _, media_partners_collection, _, _ = get_db_collections()
    
    existing = await media_partners_collection.find_one({"id": media_partner_id}, {"_id": 0})
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Media partner not found"
        )
    
    update_data = media_partner.model_dump()
    await media_partners_collection.update_one({"id": media_partner_id}, {"$set": update_data})
    
    updated = await media_partners_collection.find_one({"id": media_partner_id}, {"_id": 0})
    return MediaPartner(**updated)


@admin_router.delete("/media-partners/{media_partner_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_media_partner(media_partner_id: str, _: bool = Depends(verify_admin_token)):
    """Delete a media partner"""
    _, _, media_partners_collection, _, _ = get_db_collections()
    
    result = await media_partners_collection.delete_one({"id": media_partner_id})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Media partner not found"
        )
    
    return None


# ====================
# SCHEDULE ADMIN ENDPOINTS
# ====================

@admin_router.post("/schedule", response_model=ScheduleItem, status_code=status.HTTP_201_CREATED)
async def create_schedule_item(item: ScheduleItemCreate, _: bool = Depends(verify_admin_token)):
    """Create a new schedule item"""
    _, _, _, schedule_collection, _ = get_db_collections()
    
    item_obj = ScheduleItem(**item.model_dump())
    doc = item_obj.model_dump()
    
    await schedule_collection.insert_one(doc)
    return item_obj


@admin_router.get("/schedule", response_model=List[ScheduleItem])
async def get_all_schedule_admin(_: bool = Depends(verify_admin_token)):
    """Get all schedule items (admin view)"""
    _, _, _, schedule_collection, _ = get_db_collections()
    
    schedule = await schedule_collection.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return schedule


@admin_router.put("/schedule/{item_id}", response_model=ScheduleItem)
async def update_schedule_item(item_id: str, item: ScheduleItemCreate, _: bool = Depends(verify_admin_token)):
    """Update a schedule item"""
    _, _, _, schedule_collection, _ = get_db_collections()
    
    existing = await schedule_collection.find_one({"id": item_id}, {"_id": 0})
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule item not found"
        )
    
    update_data = item.model_dump()
    await schedule_collection.update_one({"id": item_id}, {"$set": update_data})
    
    updated = await schedule_collection.find_one({"id": item_id}, {"_id": 0})
    return ScheduleItem(**updated)


@admin_router.delete("/schedule/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_schedule_item(item_id: str, _: bool = Depends(verify_admin_token)):
    """Delete a schedule item"""
    _, _, _, schedule_collection, _ = get_db_collections()
    
    result = await schedule_collection.delete_one({"id": item_id})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule item not found"
        )
    
    return None



# ====================
# SETTINGS ADMIN ENDPOINTS
# ====================

@admin_router.get("/settings", response_model=SiteSettings)
async def get_settings_admin(_: bool = Depends(verify_admin_token)):
    """Get site settings (admin view)"""
    _, _, _, _, settings_collection = get_db_collections()
    
    settings = await settings_collection.find_one({"id": "site_settings"}, {"_id": 0})
    if not settings:
        default_settings = SiteSettings()
        await settings_collection.insert_one(default_settings.model_dump())
        return default_settings
    return SiteSettings(**settings)


@admin_router.put("/settings", response_model=SiteSettings)
async def update_settings(settings_update: dict, _: bool = Depends(verify_admin_token)):  # Changed from SiteSettingsUpdate to dict
    """Update site settings"""
    _, _, _, _, settings_collection = get_db_collections()
    
    # Get current settings
    current = await settings_collection.find_one({"id": "site_settings"}, {"_id": 0})
    if not current:
        # Create default if not exists
        current = SiteSettings().model_dump()
    
    # Update with new values
    current.update(settings_update)
    
    # Save to database
    await settings_collection.update_one(
        {"id": "site_settings"},
        {"$set": current},
        upsert=True
    )
    
    # Return updated settings
    updated = await settings_collection.find_one({"id": "site_settings"}, {"_id": 0})
    return SiteSettings(**updated)
