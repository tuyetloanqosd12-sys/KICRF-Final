# 📚 KICRF API Documentation

## Base URL
```
Development: http://localhost:8001
Production: https://api.yourdomain.com
```

## Authentication

Admin endpoints require authentication via Bearer token:
```http
Authorization: Bearer YOUR_ADMIN_TOKEN
```

---

## 📋 Table of Contents
- [Public Endpoints](#public-endpoints)
- [Admin Endpoints](#admin-endpoints)
- [Models](#models)
- [Error Responses](#error-responses)

---

## Public Endpoints

### Root
Get API information
```http
GET /api/
```

**Response:**
```json
{
  "message": "KICRF Crypto Track API",
  "version": "1.0.0",
  "docs": "/docs",
  "health": "/api/health"
}
```

---

### Health Check
Check API and database health
```http
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "timestamp": "2026-02-19T10:30:00.000000"
}
```

---

### Registration

#### Register for Event
```http
POST /api/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "company": "Tech Corp",
  "message": "Looking forward to the event!"
}
```

**Response (201):**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "John Doe",
  "email": "john@example.com",
  "company": "Tech Corp",
  "message": "Looking forward to the event!",
  "registered_at": "2026-02-19T10:30:00.000000",
  "status": "pending"
}
```

**Errors:**
- `400`: Email already registered
- `422`: Validation error
- `500`: Server error

---

#### Get All Registrations
```http
GET /api/registrations?limit=100&skip=0
```

**Response:**
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "John Doe",
    "email": "john@example.com",
    "company": "Tech Corp",
    "message": "Looking forward to the event!",
    "registered_at": "2026-02-19T10:30:00.000000",
    "status": "pending"
  }
]
```

---

### Newsletter

#### Subscribe to Newsletter
```http
POST /api/newsletter/subscribe
Content-Type: application/json

{
  "email": "subscriber@example.com"
}
```

**Response (201):**
```json
{
  "id": "660e8400-e29b-41d4-a716-446655440001",
  "email": "subscriber@example.com",
  "subscribed_at": "2026-02-19T10:30:00.000000",
  "is_active": true
}
```

---

### Speakers

#### Get All Speakers
```http
GET /api/speakers
```

**Response:**
```json
[
  {
    "id": "770e8400-e29b-41d4-a716-446655440002",
    "name": "Jane Smith",
    "title": "Chief Security Officer",
    "title_en": "Chief Security Officer",
    "company": "CyberSec Inc",
    "company_en": "CyberSec Inc",
    "photo": "/uploads/photo.jpg",
    "bio": "Expert in blockchain security...",
    "bio_en": "Expert in blockchain security...",
    "social_links": {
      "twitter": "https://twitter.com/janesmith",
      "linkedin": "https://linkedin.com/in/janesmith"
    },
    "order": 1
  }
]
```

---

#### Get Speaker by ID
```http
GET /api/speakers/{speaker_id}
```

**Response:**
```json
{
  "id": "770e8400-e29b-41d4-a716-446655440002",
  "name": "Jane Smith",
  "title": "Chief Security Officer",
  "company": "CyberSec Inc",
  "photo": "/uploads/photo.jpg",
  "bio": "Expert in blockchain security...",
  "social_links": {...},
  "order": 1
}
```

**Errors:**
- `404`: Speaker not found

---

### Partners

#### Get All Partners
```http
GET /api/partners
```

**Response:**
```json
[
  {
    "id": "880e8400-e29b-41d4-a716-446655440003",
    "name": "Partner Corp",
    "logo": "/uploads/logo.png",
    "tier": "platinum",
    "website_url": "https://partner.com",
    "order": 1
  }
]
```

---

### Media Partners

#### Get All Media Partners
```http
GET /api/media-partners
```

**Response:**
```json
[
  {
    "id": "990e8400-e29b-41d4-a716-446655440004",
    "name": "Media Outlet",
    "logo": "/uploads/media-logo.png",
    "website_url": "https://media.com",
    "order": 1
  }
]
```

---

### Schedule

#### Get Event Schedule
```http
GET /api/schedule
```

**Response:**
```json
[
  {
    "id": "aa0e8400-e29b-41d4-a716-446655440005",
    "time": "09:00 - 10:00",
    "title": "Opening Keynote",
    "title_en": "Opening Keynote",
    "speaker": "Jane Smith",
    "speakers": null,
    "type": "keynote",
    "description": "Welcome to KICRF 2026",
    "description_en": "Welcome to KICRF 2026",
    "order": 1
  }
]
```

---

### Statistics

#### Get Event Statistics
```http
GET /api/stats
```

**Response:**
```json
{
  "total_registrations": 150,
  "pending_registrations": 50,
  "approved_registrations": 100,
  "newsletter_subscribers": 300,
  "top_companies": [
    {
      "company": "Tech Corp",
      "registrations": 10
    }
  ]
}
```

---

### Site Settings

#### Get Site Settings
```http
GET /api/settings
```

**Response:**
```json
{
  "id": "site_settings",
  "register_button_url": "https://forms.office.com/...",
  "program_button_url": "https://cyberforumkyiv.org/",
  "speaker_register_url": "https://forms.office.com/...",
  "participant_register_url": "https://forms.office.com/...",
  "stats_experts": "50+",
  "stats_attendees": "1000+",
  "stats_partners": "30+",
  "stats_countries": "15+",
  "cta_become_part_url": "https://forms.office.com/...",
  "cta_learn_more_url": "https://cyberforumkyiv.org/",
  "venue_revealed": false,
  "venue_name": "TBD",
  "venue_name_en": "TBD",
  "venue_address": "Kyiv, Ukraine",
  "venue_address_en": "Kyiv, Ukraine",
  "venue_url": null,
  "venue_lat": null,
  "venue_lng": null
}
```

---

### Contact

#### Send Contact Message
```http
POST /api/contact
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Partnership Inquiry",
  "message": "I would like to discuss partnership opportunities..."
}
```

**Response (201):**
```json
{
  "id": "bb0e8400-e29b-41d4-a716-446655440006",
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Partnership Inquiry",
  "message": "I would like to discuss partnership opportunities...",
  "created_at": "2026-02-19T10:30:00.000000",
  "status": "new"
}
```

---

### Analytics

#### Track Analytics Event
```http
POST /api/analytics/track
Content-Type: application/json

{
  "event_type": "button_click",
  "event_name": "register_speaker",
  "page_url": "https://kicrf.org",
  "user_agent": "Mozilla/5.0...",
  "referrer": "https://google.com",
  "session_id": "session-123",
  "metadata": {
    "button_text": "Register as Speaker"
  }
}
```

**Response (201):**
```json
{
  "status": "success",
  "event_id": "cc0e8400-e29b-41d4-a716-446655440007"
}
```

---

#### Get Analytics Summary
```http
GET /api/analytics/summary?days=30
```

**Response:**
```json
{
  "period_days": 30,
  "date_range": {
    "start": "2026-01-20T00:00:00.000000",
    "end": "2026-02-19T23:59:59.999999"
  },
  "total_page_views": 5000,
  "unique_sessions": 2000,
  "total_button_clicks": 500,
  "speaker_registrations": 50,
  "participant_registrations": 150,
  "total_registrations": 200,
  "conversion_rate": 4.0,
  "avg_time_on_site": 180.5,
  "top_referrers": [
    {
      "referrer": "https://google.com",
      "count": 1500
    }
  ],
  "button_clicks_breakdown": {
    "register_speaker": 50,
    "register_participant": 150
  },
  "page_views_by_hour": [...],
  "returning_visitors": 500,
  "new_visitors": 1500,
  "visitor_type_ratio": {
    "returning": 25.0,
    "new": 75.0
  },
  "user_journey": [...],
  "exit_pages": [...],
  "device_breakdown": [...],
  "conversion_funnel": [...],
  "countries": [...],
  "cities": [...]
}
```

---

## Admin Endpoints

All admin endpoints require the `Authorization: Bearer <token>` header.

### Speakers Management

#### Create Speaker
```http
POST /api/admin/speakers
Authorization: Bearer YOUR_ADMIN_TOKEN
Content-Type: application/json

{
  "name": "Jane Smith",
  "title": "Chief Security Officer",
  "title_en": "Chief Security Officer",
  "company": "CyberSec Inc",
  "company_en": "CyberSec Inc",
  "photo": "/uploads/photo.jpg",
  "bio": "Expert in blockchain security...",
  "bio_en": "Expert in blockchain security...",
  "social_links": {
    "twitter": "https://twitter.com/janesmith",
    "linkedin": "https://linkedin.com/in/janesmith"
  },
  "order": 1
}
```

**Response (201):**
```json
{
  "id": "770e8400-e29b-41d4-a716-446655440002",
  "name": "Jane Smith",
  ...
}
```

---

#### Update Speaker
```http
PUT /api/admin/speakers/{speaker_id}
Authorization: Bearer YOUR_ADMIN_TOKEN
Content-Type: application/json

{
  "name": "Jane Smith Updated",
  ...
}
```

**Response:**
```json
{
  "id": "770e8400-e29b-41d4-a716-446655440002",
  "name": "Jane Smith Updated",
  ...
}
```

**Errors:**
- `404`: Speaker not found
- `401`: Unauthorized

---

#### Delete Speaker
```http
DELETE /api/admin/speakers/{speaker_id}
Authorization: Bearer YOUR_ADMIN_TOKEN
```

**Response (204):** No content

---

### Partners Management

Similar CRUD operations for:
- `POST /api/admin/partners`
- `GET /api/admin/partners`
- `PUT /api/admin/partners/{partner_id}`
- `DELETE /api/admin/partners/{partner_id}`

---

### Media Partners Management

Similar CRUD operations for:
- `POST /api/admin/media-partners`
- `GET /api/admin/media-partners`
- `PUT /api/admin/media-partners/{media_partner_id}`
- `DELETE /api/admin/media-partners/{media_partner_id}`

---

### Schedule Management

Similar CRUD operations for:
- `POST /api/admin/schedule`
- `GET /api/admin/schedule`
- `PUT /api/admin/schedule/{item_id}`
- `DELETE /api/admin/schedule/{item_id}`

---

### Settings Management

#### Get Site Settings (Admin)
```http
GET /api/admin/settings
Authorization: Bearer YOUR_ADMIN_TOKEN
```

---

#### Update Site Settings
```http
PUT /api/admin/settings
Authorization: Bearer YOUR_ADMIN_TOKEN
Content-Type: application/json

{
  "venue_revealed": true,
  "venue_name": "Congress Center",
  "venue_name_en": "Congress Center",
  "venue_address": "Main St 123, Kyiv",
  "venue_address_en": "Main St 123, Kyiv",
  "venue_lat": 50.4501,
  "venue_lng": 30.5234
}
```

**Response:**
```json
{
  "id": "site_settings",
  "venue_revealed": true,
  ...
}
```

---

### File Upload

#### Upload Image
```http
POST /api/upload/image
Content-Type: multipart/form-data

file: <binary data>
```

**Response:**
```json
{
  "url": "/uploads/550e8400-e29b-41d4-a716-446655440000.jpg",
  "filename": "550e8400-e29b-41d4-a716-446655440000.jpg",
  "original_filename": "photo.jpg"
}
```

**Constraints:**
- **Max file size**: 5MB
- **Allowed formats**: .jpg, .jpeg, .png, .gif, .webp, .svg
- **Returns**: Relative URL to uploaded file

---

## Models

### Registration
```typescript
{
  id: string;           // UUID
  name: string;         // 2-100 chars
  email: string;        // Valid email
  company: string;      // 2-200 chars
  message?: string;     // Optional, max 1000 chars
  registered_at: datetime;
  status: "pending" | "approved" | "rejected";
}
```

### Speaker
```typescript
{
  id: string;
  name: string;         // 2-100 chars
  title: string;        // 2-200 chars
  title_en?: string;    // Optional English translation
  company: string;      // 2-200 chars
  company_en?: string;  // Optional English translation
  photo: string;        // URL to photo
  bio: string;          // 10-2000 chars
  bio_en?: string;      // Optional English bio
  social_links?: object;
  order: number;
}
```

### Partner
```typescript
{
  id: string;
  name: string;                           // 2-100 chars
  logo: string;                           // URL to logo
  tier: "platinum" | "gold" | "silver" | "none";
  website_url?: string;
  order: number;
}
```

### ScheduleItem
```typescript
{
  id: string;
  time: string;                                    // "HH:MM - HH:MM"
  title: string;
  title_en?: string;
  speaker?: string;                                // Single speaker name
  speakers?: string[];                             // Multiple speakers
  type: "keynote" | "panel" | "workshop" | "break" | "session" | "networking" | "speech";
  description?: string;
  description_en?: string;
  order: number;
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Ця email адреса вже зареєстрована"
}
```

### 401 Unauthorized
```json
{
  "detail": "Invalid admin token"
}
```

### 404 Not Found
```json
{
  "detail": "Спікера не знайдено"
}
```

### 422 Validation Error
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "value is not a valid email address",
      "type": "value_error.email"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Помилка при реєстрації"
}
```

---

## Rate Limiting

Currently no rate limiting is implemented. Consider adding in production:
- Public endpoints: 100 requests/minute
- Admin endpoints: 1000 requests/minute
- Upload endpoints: 10 requests/minute

---

## Pagination

For endpoints that support pagination:
```http
GET /api/registrations?limit=50&skip=100
```

**Parameters:**
- `limit`: Number of items to return (default: 100, max: 1000)
- `skip`: Number of items to skip (default: 0)

---

## Interactive API Documentation

Visit `/docs` when the backend is running for interactive Swagger UI documentation.

---

**Last Updated**: December 2025
**API Version**: 1.0.0
