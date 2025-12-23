# 🚀 KICRF Deployment Guide

This guide covers deployment options for the KICRF Crypto Track application.

## 📋 Table of Contents
- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Production Build](#production-build)
- [Deployment Options](#deployment-options)
- [Post-Deployment](#post-deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

## Prerequisites

- **Server**: Ubuntu 20.04+ or similar Linux distribution
- **Python**: 3.11+
- **Node.js**: 18+
- **MongoDB**: 4.5+
- **Nginx**: For reverse proxy
- **SSL Certificate**: For HTTPS (Let's Encrypt recommended)
- **Domain**: Configured and pointing to your server

## Environment Setup

### 1. Server Preparation

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install -y python3.11 python3.11-venv python3-pip \
                    nodejs npm mongodb nginx certbot python3-certbot-nginx

# Install Yarn
npm install -g yarn
```

### 2. Clone Repository

```bash
cd /var/www
git clone https://github.com/FOMOwiki/KICRF.git
cd KICRF
```

### 3. Configure Environment Variables

**Backend:**
```bash
cd backend
cp .env.example .env
nano .env
```

Update with production values:
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=kicrf_production
CORS_ORIGINS=https://yourdomain.com
ADMIN_TOKEN=CHANGE_THIS_TO_SECURE_TOKEN
```

**Frontend:**
```bash
cd ../frontend
cp .env.example .env
nano .env
```

Update with production values:
```env
REACT_APP_BACKEND_URL=https://api.yourdomain.com
ENABLE_HEALTH_CHECK=false
```

## Production Build

### Backend

```bash
cd /var/www/KICRF/backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Test the application
python -m pytest
```

### Frontend

```bash
cd /var/www/KICRF/frontend

# Install dependencies
yarn install

# Build for production
yarn build
```

## Deployment Options

### Option 1: Systemd Service (Recommended)

#### Backend Service

Create `/etc/systemd/system/kicrf-backend.service`:

```ini
[Unit]
Description=KICRF Backend API
After=network.target mongodb.service

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/KICRF/backend
Environment="PATH=/var/www/KICRF/backend/venv/bin"
ExecStart=/var/www/KICRF/backend/venv/bin/uvicorn server:app \
          --host 0.0.0.0 \
          --port 8001 \
          --workers 4

Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable kicrf-backend
sudo systemctl start kicrf-backend
sudo systemctl status kicrf-backend
```

#### Nginx Configuration

Create `/etc/nginx/sites-available/kicrf`:

```nginx
# Backend API
server {
    listen 80;
    server_name api.yourdomain.com;

    location / {
        proxy_pass http://localhost:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

# Frontend
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    root /var/www/KICRF/frontend/build;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    # Cache static assets
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # Uploads directory
    location /uploads/ {
        alias /var/www/KICRF/frontend/public/uploads/;
        access_log off;
        expires 30d;
    }
}
```

Enable site and SSL:
```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/kicrf /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx

# Setup SSL with Let's Encrypt
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com -d api.yourdomain.com
```

### Option 2: Docker Deployment

Coming soon...

### Option 3: Cloud Platforms

#### Vercel (Frontend Only)

```bash
cd frontend

# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

#### Railway/Render (Full Stack)

1. Connect your GitHub repository
2. Set environment variables
3. Configure build commands:
   - **Backend**: `cd backend && pip install -r requirements.txt`
   - **Frontend**: `cd frontend && yarn && yarn build`
4. Set start commands:
   - **Backend**: `cd backend && uvicorn server:app --host 0.0.0.0 --port $PORT`
   - **Frontend**: Serve static files from `frontend/build`

## MongoDB Configuration

### Secure MongoDB

```bash
# Start MongoDB with authentication
sudo systemctl start mongodb

# Create admin user
mongosh

use admin
db.createUser({
  user: "admin",
  pwd: "SECURE_PASSWORD",
  roles: ["root"]
})

# Create database user
use kicrf_production
db.createUser({
  user: "kicrf_user",
  pwd: "SECURE_PASSWORD",
  roles: [
    { role: "readWrite", db: "kicrf_production" }
  ]
})
```

Update backend `.env`:
```env
MONGO_URL=mongodb://kicrf_user:SECURE_PASSWORD@localhost:27017/kicrf_production
```

### Database Backup

```bash
# Create backup script
sudo nano /usr/local/bin/backup-kicrf-db.sh
```

```bash
#!/bin/bash
BACKUP_DIR="/var/backups/mongodb"
DATE=$(date +%Y%m%d_%H%M%S)
mkdir -p $BACKUP_DIR

mongodump --uri="mongodb://kicrf_user:SECURE_PASSWORD@localhost:27017/kicrf_production" \
          --out="$BACKUP_DIR/backup_$DATE"

# Keep only last 7 days
find $BACKUP_DIR -type d -mtime +7 -exec rm -rf {} +
```

Make executable and schedule:
```bash
sudo chmod +x /usr/local/bin/backup-kicrf-db.sh
sudo crontab -e

# Add daily backup at 2 AM
0 2 * * * /usr/local/bin/backup-kicrf-db.sh
```

## Post-Deployment

### 1. Verify Services

```bash
# Check backend
curl https://api.yourdomain.com/api/health

# Check frontend
curl https://yourdomain.com

# Check admin panel
curl https://yourdomain.com/admin
```

### 2. Create Admin Access

The admin panel is accessible at `https://yourdomain.com/admin`

Use the token from `backend/.env`:
```
https://yourdomain.com/admin?token=YOUR_ADMIN_TOKEN
```

### 3. Test Complete Flow

1. Visit main website
2. Register for event
3. Subscribe to newsletter
4. Access admin panel
5. Add speaker
6. Upload image
7. Update settings
8. View analytics

## Monitoring

### Setup Monitoring

```bash
# Install monitoring tools
sudo apt install -y htop iotop nethogs

# Monitor backend logs
sudo journalctl -u kicrf-backend -f

# Monitor Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log

# Monitor MongoDB
mongosh --eval "db.serverStatus()"
```

### Health Checks

Add to crontab:
```bash
# Check API health every 5 minutes
*/5 * * * * curl -f https://api.yourdomain.com/api/health || systemctl restart kicrf-backend
```

## Performance Optimization

### 1. Enable Gzip Compression

Add to Nginx configuration:
```nginx
gzip on;
gzip_vary on;
gzip_proxied any;
gzip_comp_level 6;
gzip_types text/plain text/css text/xml text/javascript application/json application/javascript application/xml+rss;
```

### 2. Configure MongoDB Indexes

```javascript
// Create indexes for better performance
db.speakers.createIndex({ "order": 1 });
db.partners.createIndex({ "order": 1 });
db.registrations.createIndex({ "email": 1 }, { unique: true });
db.analytics_events.createIndex({ "timestamp": -1 });
db.analytics_events.createIndex({ "session_id": 1 });
```

### 3. Setup CDN (Optional)

Use Cloudflare or similar CDN for:
- Static assets caching
- DDoS protection
- SSL/TLS
- Performance optimization

## Security Checklist

- [ ] Changed default `ADMIN_TOKEN`
- [ ] Configured proper `CORS_ORIGINS` (not "*")
- [ ] HTTPS enabled with valid SSL certificate
- [ ] MongoDB authentication enabled
- [ ] Firewall configured (UFW or iptables)
- [ ] Regular backups scheduled
- [ ] Monitoring and alerting setup
- [ ] File upload validation in place
- [ ] Rate limiting configured
- [ ] Security headers configured in Nginx
- [ ] Regular security updates scheduled

## Troubleshooting

### Backend Not Starting

```bash
# Check logs
sudo journalctl -u kicrf-backend -n 100

# Check Python dependencies
cd /var/www/KICRF/backend
source venv/bin/activate
pip list

# Test manually
python -m uvicorn server:app --host 0.0.0.0 --port 8001
```

### Frontend Not Loading

```bash
# Check Nginx configuration
sudo nginx -t

# Check Nginx logs
sudo tail -f /var/log/nginx/error.log

# Verify build exists
ls -la /var/www/KICRF/frontend/build
```

### Database Connection Issues

```bash
# Check MongoDB status
sudo systemctl status mongodb

# Test connection
mongosh "mongodb://kicrf_user:PASSWORD@localhost:27017/kicrf_production"

# Check MongoDB logs
sudo tail -f /var/log/mongodb/mongod.log
```

### SSL Certificate Issues

```bash
# Renew certificate
sudo certbot renew

# Test SSL
curl -vI https://yourdomain.com
```

## Rollback Strategy

If deployment fails:

```bash
# Stop services
sudo systemctl stop kicrf-backend

# Restore from backup
cd /var/www
mv KICRF KICRF.failed
git clone https://github.com/FOMOwiki/KICRF.git
cd KICRF
git checkout <previous-stable-tag>

# Restore database backup
mongorestore --uri="mongodb://kicrf_user:PASSWORD@localhost:27017/kicrf_production" \
             /var/backups/mongodb/backup_YYYYMMDD_HHMMSS/kicrf_production

# Restart services
sudo systemctl start kicrf-backend
```

## Support

For deployment assistance:
- Check GitHub Issues
- Review documentation
- Contact development team

---

**Last Updated**: December 2025
