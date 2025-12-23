from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime, timezone
import uuid

# Registration Models
class RegistrationCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    company: str = Field(..., min_length=2, max_length=200)
    message: Optional[str] = Field(None, max_length=1000)

class Registration(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    company: str
    message: Optional[str] = None
    registered_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    status: str = Field(default="pending")  # pending, approved, rejected

# Newsletter Models
class NewsletterSubscribe(BaseModel):
    email: EmailStr

class NewsletterSubscription(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: str
    subscribed_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    is_active: bool = True

# Speaker Models
class SpeakerCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    title: str = Field(..., min_length=2, max_length=200)
    title_en: Optional[str] = Field(None, min_length=2, max_length=200)
    company: str = Field(..., min_length=2, max_length=200)
    company_en: Optional[str] = Field(None, min_length=2, max_length=200)
    photo: str
    bio: str = Field(..., min_length=10, max_length=2000)
    bio_en: Optional[str] = Field(None, min_length=10, max_length=2000)
    social_links: Optional[dict] = None
    order: int = 0

class Speaker(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    title: str
    title_en: Optional[str] = None
    company: str
    company_en: Optional[str] = None
    photo: str
    bio: str
    bio_en: Optional[str] = None
    social_links: Optional[dict] = None
    order: int = 0

# Partner Models
class PartnerCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    logo: str
    tier: str = Field(..., pattern="^(platinum|gold|silver|none)$")
    website_url: Optional[str] = None
    order: int = 0

class Partner(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    logo: str
    tier: str
    website_url: Optional[str] = None
    order: int = 0

# Media Partner Models
class MediaPartnerCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    logo: str
    website_url: Optional[str] = None
    order: int = 0

class MediaPartner(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    logo: str
    website_url: Optional[str] = None
    order: int = 0

# Schedule/Program Models
class ScheduleItemCreate(BaseModel):
    time: str = Field(..., min_length=3, max_length=50)
    title: str = Field(..., min_length=3, max_length=200)
    title_en: Optional[str] = Field(None, min_length=3, max_length=200)
    speaker: Optional[str] = None
    speakers: Optional[List[str]] = None  # For panel discussions
    type: str = Field(..., pattern="^(keynote|panel|workshop|break|session|networking|speech)$")
    description: Optional[str] = Field(None, max_length=1000)
    description_en: Optional[str] = Field(None, max_length=1000)
    order: int = 0

class ScheduleItem(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    time: str
    title: str
    title_en: Optional[str] = None
    speaker: Optional[str] = None
    speakers: Optional[List[str]] = None  # For panel discussions
    type: str  # keynote, panel, workshop, break, session, networking, speech
    description: Optional[str] = None
    description_en: Optional[str] = None
    order: int = 0

# Stats Models
class EventStats(BaseModel):
    total_registrations: int
    pending_registrations: int
    approved_registrations: int
    newsletter_subscribers: int
    top_companies: List[dict]

# Contact/Feedback Models
class ContactMessage(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    subject: str = Field(..., min_length=3, max_length=200)
    message: str = Field(..., min_length=10, max_length=2000)

class ContactMessageDB(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: str
    subject: str
    message: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    status: str = Field(default="new")  # new, read, replied


# Site Settings Models
class SiteSettingsUpdate(BaseModel):
    register_button_url: Optional[str] = None
    program_button_url: Optional[str] = None
    speaker_register_url: Optional[str] = None
    participant_register_url: Optional[str] = None
    # Statistics
    stats_experts: Optional[str] = None
    stats_attendees: Optional[str] = None
    stats_partners: Optional[str] = None
    stats_countries: Optional[str] = None
    # CTA URLs
    cta_become_part_url: Optional[str] = None
    cta_learn_more_url: Optional[str] = None

class SiteSettings(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default="site_settings")
    register_button_url: Optional[str] = Field(default="https://forms.office.com/Pages/ResponsePage.aspx?id=N5o-n14Uc0qrkY_28dSZpMwhjXeqEA1AklK8Zo_IMaxUM0hLTVY4UVM4UDM2UTlQT0xFNThGUjVFUC4u")
    program_button_url: Optional[str] = Field(default="https://cyberforumkyiv.org/")
    speaker_register_url: Optional[str] = Field(default="https://forms.office.com/Pages/ResponsePage.aspx?id=N5o-n14Uc0qrkY_28dSZpMwhjXeqEA1AklK8Zo_IMaxUM0hLTVY4UVM4UDM2UTlQT0xFNThGUjVFUC4u")
    participant_register_url: Optional[str] = Field(default="https://forms.office.com/Pages/ResponsePage.aspx?id=N5o-n14Uc0qrkY_28dSZpMwhjXeqEA1AklK8Zo_IMaxUM0hLTVY4UVM4UDM2UTlQT0xFNThGUjVFUC4u")
    # Statistics
    stats_experts: Optional[str] = Field(default="50+")
    stats_attendees: Optional[str] = Field(default="1000+")
    stats_partners: Optional[str] = Field(default="30+")
    stats_countries: Optional[str] = Field(default="15+")
    # CTA URLs
    cta_become_part_url: Optional[str] = Field(default="https://forms.office.com/Pages/ResponsePage.aspx?id=N5o-n14Uc0qrkY_28dSZpMwhjXeqEA1AklK8Zo_IMaxUM0hLTVY4UVM4UDM2UTlQT0xFNThGUjVFUC4u")
    cta_learn_more_url: Optional[str] = Field(default="https://cyberforumkyiv.org/")
    # Venue settings
    venue_revealed: Optional[bool] = Field(default=False)
    venue_name: Optional[str] = Field(default="ТРЦ Парковий")
    venue_name_en: Optional[str] = Field(default="Parkovy Mall")
    venue_address: Optional[str] = Field(default="пр-т Героїв Сталінграда, 6, Київ, 04210")
    venue_address_en: Optional[str] = Field(default="Heroiv Stalinhrada Ave, 6, Kyiv, 04210")
    venue_url: Optional[str] = Field(default="https://parkovy.info/")
    venue_lat: Optional[float] = Field(default=50.484146)
    venue_lng: Optional[float] = Field(default=30.496384)


# Analytics Models
class AnalyticsEvent(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    event_type: str  # page_view, button_click, scroll, time_on_page, session_start, etc
    event_name: str  # register_speaker, register_participant, hero_cta, etc
    page_url: str
    user_agent: Optional[str] = None
    referrer: Optional[str] = None
    session_id: Optional[str] = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: Optional[dict] = None  # Additional data like scroll_depth, time_spent, etc

class AnalyticsEventCreate(BaseModel):
    event_type: str
    event_name: str
    page_url: str
    user_agent: Optional[str] = None
    referrer: Optional[str] = None
    session_id: Optional[str] = None
    metadata: Optional[dict] = None

class AnalyticsSummary(BaseModel):
    total_page_views: int
    unique_sessions: int
    total_button_clicks: int
    speaker_registrations: int
    participant_registrations: int
    conversion_rate: float
    avg_time_on_site: float
    top_referrers: List[dict]
    button_clicks_breakdown: dict
    page_views_by_hour: List[dict]
