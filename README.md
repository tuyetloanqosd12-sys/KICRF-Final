# 🔐 KICRF Crypto Track - Official Website

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110.1-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-19.0.0-61DAFB.svg?style=flat&logo=react&logoColor=white)](https://reactjs.org)
[![MongoDB](https://img.shields.io/badge/MongoDB-4.5.0-47A248.svg?style=flat&logo=mongodb&logoColor=white)](https://www.mongodb.com)

Official website for the **Kyiv International Cybersecurity Resilience Forum - Crypto Track 2026**. A full-stack web application featuring event management, speaker registration, analytics dashboard, and multilingual support.

## 🌟 Features

### 🎯 Core Functionality
- **Event Management**: Complete event information with dynamic venue reveal
- **Speaker Management**: Admin panel for managing speakers, partners, and schedule
- **Registration System**: Participant and speaker registration with validation
- **Analytics Dashboard**: Comprehensive visitor tracking and conversion analytics
- **Multilingual Support**: Full Ukrainian 🇺🇦 and English 🇬🇧 localization
- **Responsive Design**: Mobile-first approach with full tablet and desktop support

### 🛠 Technical Features
- **RESTful API**: FastAPI backend with async support
- **Real-time Updates**: Hot reload for both frontend and backend
- **Image Upload**: Direct image upload system with validation
- **Admin Authentication**: Token-based admin access control
- **SEO Optimized**: Sitemap, robots.txt, and meta tags
- **Analytics Tracking**: Custom analytics system with user journey mapping

## 🏗 Tech Stack

### Backend
- **Framework**: FastAPI 0.110.1
- **Database**: MongoDB with Motor (async driver)
- **Authentication**: JWT-based token authentication
- **File Storage**: Local file system for uploads
- **Validation**: Pydantic models with comprehensive validation

### Frontend
- **Framework**: React 19.0.0
- **Routing**: React Router DOM 7.5.1
- **UI Components**: Radix UI + shadcn/ui
- **Styling**: Tailwind CSS 3.4.17
- **Animation**: Spline 3D animations
- **Internationalization**: i18next + react-i18next
- **Form Handling**: React Hook Form with Zod validation
- **State Management**: React Hooks

### DevOps
- **Build Tool**: Craco (Create React App Configuration Override)
- **Linting**: ESLint + Ruff (Python)
- **Version Control**: Git
- **Package Manager**: Yarn (Frontend), pip (Backend)

## 📁 Project Structure

```
KICRF/
├── backend/                    # FastAPI Backend
│   ├── server.py              # Main FastAPI application
│   ├── models.py              # Pydantic models
│   ├── admin_routes.py        # Admin API endpoints
│   ├── analytics_routes.py    # Analytics endpoints
│   ├── upload_routes.py       # File upload handling
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Environment variables (not in git)
│   └── .env.example           # Environment template
│
├── frontend/                   # React Frontend
│   ├── public/                # Static files
│   │   ├── uploads/           # Uploaded images
│   │   ├── index.html         # HTML template
│   │   ├── manifest.json      # PWA manifest
│   │   ├── robots.txt         # SEO robots file
│   │   └── sitemap.xml        # SEO sitemap
│   │
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── ui/           # Reusable UI components
│   │   │   ├── LanguageSwitcher.jsx
│   │   │   ├── ImageUploader.jsx
│   │   │   └── AnalyticsDashboard.jsx
│   │   │
│   │   ├── pages/            # Page components
│   │   │   ├── Home.jsx      # Main landing page
│   │   │   └── AdminPanel.jsx # Admin dashboard
│   │   │
│   │   ├── hooks/            # Custom React hooks
│   │   │   ├── useAnimations.js
│   │   │   ├── useLocalizedContent.js
│   │   │   └── use-toast.js
│   │   │
│   │   ├── utils/            # Utility functions
│   │   │   ├── api.js        # API client
│   │   │   └── analytics.js  # Analytics tracking
│   │   │
│   │   ├── locales/          # i18n translations
│   │   │   ├── en.json       # English translations
│   │   │   └── uk.json       # Ukrainian translations
│   │   │
│   │   ├── App.js            # Root component
│   │   ├── App.css           # Global styles
│   │   ├── responsive.css    # Mobile responsive styles
│   │   ├── i18n.js           # i18next configuration
│   │   └── index.js          # Application entry point
│   │
│   ├── package.json          # Node dependencies
│   ├── .env                  # Environment variables (not in git)
│   ├── .env.example          # Environment template
│   ├── tailwind.config.js    # Tailwind configuration
│   ├── postcss.config.js     # PostCSS configuration
│   └── craco.config.js       # Craco configuration
│
├── tests/                     # Test files
├── README.md                  # This file
├── .gitignore                # Git ignore rules
└── test_result.md            # Testing documentation
```

## 🚀 Getting Started

### Prerequisites

- **Node.js**: 16.x or higher
- **Python**: 3.11 or higher
- **MongoDB**: 4.5 or higher
- **Yarn**: 1.22.22 or higher

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/FOMOwiki/KICRF.git
   cd KICRF
   ```

2. **Backend Setup**
   ```bash
   cd backend
   
   # Create virtual environment (recommended)
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Configure environment
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   
   # Install dependencies
   yarn install
   
   # Configure environment
   cp .env.example .env
   # Edit .env with your backend URL
   ```

4. **Start MongoDB**
   ```bash
   # Using MongoDB Community Edition
   mongod --dbpath /path/to/data/directory
   
   # Or using Docker
   docker run -d -p 27017:27017 --name mongodb mongo:4.5
   ```

### Running the Application

#### Development Mode

**Terminal 1 - Backend:**
```bash
cd backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

**Terminal 2 - Frontend:**
```bash
cd frontend
yarn start
```

The application will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8001
- **API Documentation**: http://localhost:8001/docs

#### Production Mode

**Backend:**
```bash
cd backend
uvicorn server:app --host 0.0.0.0 --port 8001 --workers 4
```

**Frontend:**
```bash
cd frontend
yarn build
# Serve the build folder with your preferred static file server
```

## 🔐 Admin Panel Access

The admin panel is accessible at `/admin` route.

**Access URL**: `http://localhost:3000/admin`

**Authentication**: Use the admin token configured in `backend/.env`:
```
ADMIN_TOKEN=your_secure_admin_token_here
```

You can pass the token in two ways:
1. **URL Parameter**: `http://localhost:3000/admin?token=your_token`
2. **Login Form**: Enter the token directly in the admin login page

### Admin Panel Features
- 📊 **Dashboard**: Overview of registrations, speakers, and analytics
- 👥 **Speaker Management**: Add, edit, delete speakers
- 🤝 **Partner Management**: Manage sponsors and partners
- 📰 **Media Partners**: Manage media partner logos
- 📅 **Schedule Management**: Configure event program
- ⚙️ **Site Settings**: Update URLs, statistics, venue information
- 📸 **Image Upload**: Direct image upload for speakers/partners
- 📈 **Analytics**: View visitor statistics and conversion metrics

## 🌐 API Documentation

### Public Endpoints

#### Events & Registration
```
GET    /api/                    # API information
GET    /api/health              # Health check
POST   /api/register            # Register for event
GET    /api/registrations       # Get all registrations
POST   /api/newsletter/subscribe # Subscribe to newsletter
```

#### Content
```
GET    /api/speakers            # Get all speakers
GET    /api/speakers/{id}       # Get speaker by ID
GET    /api/partners            # Get all partners
GET    /api/media-partners      # Get all media partners
GET    /api/schedule            # Get event schedule
GET    /api/settings            # Get site settings
```

#### Analytics
```
POST   /api/analytics/track     # Track analytics event
GET    /api/analytics/summary   # Get analytics summary
GET    /api/analytics/events    # Get recent events
```

#### Contact
```
POST   /api/contact             # Send contact message
```

### Admin Endpoints (Requires Authentication)

All admin endpoints require the `Authorization: Bearer <token>` header.

#### Speaker Management
```
POST   /api/admin/speakers      # Create speaker
GET    /api/admin/speakers      # Get all speakers
PUT    /api/admin/speakers/{id} # Update speaker
DELETE /api/admin/speakers/{id} # Delete speaker
```

#### Partner Management
```
POST   /api/admin/partners      # Create partner
GET    /api/admin/partners      # Get all partners
PUT    /api/admin/partners/{id} # Update partner
DELETE /api/admin/partners/{id} # Delete partner
```

#### Media Partner Management
```
POST   /api/admin/media-partners      # Create media partner
GET    /api/admin/media-partners      # Get all media partners
PUT    /api/admin/media-partners/{id} # Update media partner
DELETE /api/admin/media-partners/{id} # Delete media partner
```

#### Schedule Management
```
POST   /api/admin/schedule      # Create schedule item
GET    /api/admin/schedule      # Get all schedule items
PUT    /api/admin/schedule/{id} # Update schedule item
DELETE /api/admin/schedule/{id} # Delete schedule item
```

#### Settings Management
```
GET    /api/admin/settings      # Get site settings
PUT    /api/admin/settings      # Update site settings
```

#### File Upload
```
POST   /api/upload/image        # Upload image file
```

For detailed API documentation, visit `/docs` when the backend is running.

## 🌍 Internationalization

The application supports multiple languages using i18next:

- **Ukrainian** (🇺🇦) - Default language
- **English** (🇬🇧)

### Adding Translations

1. Add translation keys to `/frontend/src/locales/en.json` and `/frontend/src/locales/uk.json`
2. Use the `useTranslation` hook in components:
   ```jsx
   import { useTranslation } from 'react-i18next';
   
   function MyComponent() {
     const { t } = useTranslation();
     return <h1>{t('my.translation.key')}</h1>;
   }
   ```

## 📊 Analytics

The application includes a comprehensive analytics system that tracks:

- **Page Views**: Track which pages users visit
- **Button Clicks**: Monitor CTA effectiveness
- **User Journey**: See how users navigate through the site
- **Conversion Funnel**: Track registration flow
- **Device Types**: Desktop/Mobile/Tablet breakdown
- **Geographic Data**: Country and city distribution
- **Referrers**: Traffic sources
- **Session Duration**: Time spent on site

### Tracking Events

```javascript
import { trackButtonClick } from './utils/analytics';

// Track button click
trackButtonClick('register-button', '/register');

// Track custom event
trackEvent({
  event_type: 'custom',
  event_name: 'feature-usage',
  page_url: window.location.href,
  metadata: { feature: 'export-data' }
});
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
yarn test
```

### Linting

**Backend (Python):**
```bash
cd backend
ruff check .
```

**Frontend (JavaScript):**
```bash
cd frontend
yarn lint
```

## 🔒 Security

### Best Practices Implemented
- ✅ Environment variables for sensitive data
- ✅ Token-based admin authentication
- ✅ Input validation with Pydantic
- ✅ CORS configuration
- ✅ SQL injection prevention (NoSQL with validation)
- ✅ XSS protection through React
- ✅ File upload validation (type, size)

### Security Checklist for Deployment
- [ ] Change default `ADMIN_TOKEN` in production
- [ ] Configure proper `CORS_ORIGINS` (not "*")
- [ ] Use HTTPS in production
- [ ] Set up proper firewall rules
- [ ] Enable MongoDB authentication
- [ ] Regular security updates for dependencies
- [ ] Implement rate limiting
- [ ] Add monitoring and logging

## 🚢 Deployment

### Using Docker (Recommended)

```dockerfile
# Coming soon - Docker configuration
```

### Manual Deployment

1. **Build Frontend**
   ```bash
   cd frontend
   yarn build
   ```

2. **Deploy Backend**
   - Set up Python environment on server
   - Install dependencies
   - Configure environment variables
   - Use a process manager (PM2, Supervisor, systemd)
   - Set up reverse proxy (Nginx, Apache)

3. **Deploy Frontend**
   - Upload `build` folder to web server
   - Configure web server to serve static files
   - Set up proper routing for SPA

4. **Database**
   - Set up MongoDB with authentication
   - Configure backup strategy
   - Monitor performance

## 📝 Environment Variables

### Backend (`backend/.env`)
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=kicrf_database
CORS_ORIGINS=https://yourdomain.com
ADMIN_TOKEN=your_secure_token
```

### Frontend (`frontend/.env`)
```env
REACT_APP_BACKEND_URL=https://api.yourdomain.com
WDS_SOCKET_PORT=443
ENABLE_HEALTH_CHECK=false
```

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### Development Workflow
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Team

**Kyiv International Cybersecurity Resilience Forum**

- Website: [https://cyberforumkyiv.org/](https://cyberforumkyiv.org/)
- Contact: [Contact Form](https://cyberforumkyiv.org/)

## 🙏 Acknowledgments

- **shadcn/ui** for beautiful UI components
- **Radix UI** for accessible component primitives
- **Spline** for 3D animations
- **i18next** for internationalization
- **FastAPI** for the excellent Python framework
- **React** team for the amazing frontend library

## 📞 Support

For support, please:
1. Check the [API Documentation](http://localhost:8001/docs)
2. Open an issue on GitHub
3. Contact the development team

## 🗺 Roadmap

- [x] Event landing page
- [x] Admin panel
- [x] Analytics dashboard
- [x] Multilingual support
- [x] Mobile responsive design
- [ ] Email notifications
- [ ] Payment integration
- [ ] Docker deployment
- [ ] CI/CD pipeline
- [ ] Advanced SEO optimization

---

**Built with ❤️ for the cybersecurity community**

*Last updated: December 2025*
