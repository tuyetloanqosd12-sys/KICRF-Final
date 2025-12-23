# 🔄 Останні Оновлення / Latest Updates

**Дата:** 23 грудня 2025  
**Версія:** 1.2.0

---

## 📋 Зміст / Contents

1. [Нові типи подій в розкладі](#1-нові-типи-подій-в-розкладі)
2. [Українська мова за замовчуванням](#2-українська-мова-за-замовчуванням)
3. [Покращення безпеки](#3-покращення-безпеки)
4. [Категоризація джерел трафіку](#4-категоризація-джерел-трафіку)
5. [Інструкції по застосуванню змін](#інструкції-по-застосуванню-змін)

---

## 1. Нові типи подій в розкладі

### 🎯 Що додано:

Додано **4 нові типи подій** для більш детального розкладу:

- 📝 **Реєстрація (Registration)** - для початку події
- 🎬 **Вступ (Opening)** - вступна частина
- 📊 **Презентація (Presentation)** - для презентацій
- ❓ **Сесія питань та відповідей (Q&A Session)** - для Q&A сесій

### 📂 Змінені файли:

#### `/app/frontend/src/pages/AdminPanel.jsx`

**Локація:** Приблизно рядок 500-520

**ДО:**
```jsx
<select value={formData.type || 'session'} onChange={(e) => setFormData({ ...formData, type: e.target.value })}>
  <option value="speech">🎤 Виступ (Speech)</option>
  <option value="session">📋 Сесія (Session)</option>
  <option value="keynote">⭐ Доповідь (Keynote)</option>
  <option value="panel">👥 Панель (Panel)</option>
  <option value="workshop">🛠️ Воркшоп (Workshop)</option>
  <option value="break">☕ Перерва (Break)</option>
  <option value="networking">🤝 Нетворкінг (Networking)</option>
</select>
```

**ПІСЛЯ:**
```jsx
<select value={formData.type || 'session'} onChange={(e) => setFormData({ ...formData, type: e.target.value })}>
  <option value="registration">📝 Реєстрація (Registration)</option>
  <option value="opening">🎬 Вступ (Opening)</option>
  <option value="speech">🎤 Виступ (Speech)</option>
  <option value="presentation">📊 Презентація (Presentation)</option>
  <option value="session">📋 Сесія (Session)</option>
  <option value="qa">❓ Сесія питань та відповідей (Q&A)</option>
  <option value="keynote">⭐ Доповідь (Keynote)</option>
  <option value="panel">👥 Панель (Panel)</option>
  <option value="workshop">🛠️ Воркшоп (Workshop)</option>
  <option value="break">☕ Перерва (Break)</option>
  <option value="networking">🤝 Нетворкінг (Networking)</option>
</select>
```

#### `/app/frontend/src/locales/uk.json`

**Локація:** Приблизно рядок 175, секція `schedule.types`

**ДО:**
```json
"types": {
  "speech": "ВИСТУП",
  "session": "СЕСІЯ",
  "keynote": "ДОПОВІДЬ",
  "panel": "ПАНЕЛЬ",
  "workshop": "ВОРКШОП",
  "break": "ПЕРЕРВА",
  "networking": "НЕТВОРКІНГ"
}
```

**ПІСЛЯ:**
```json
"types": {
  "registration": "РЕЄСТРАЦІЯ",
  "opening": "ВСТУП",
  "speech": "ВИСТУП",
  "presentation": "ПРЕЗЕНТАЦІЯ",
  "session": "СЕСІЯ",
  "qa": "СЕСІЯ ПИТАНЬ ТА ВІДПОВІДЕЙ",
  "keynote": "ДОПОВІДЬ",
  "panel": "ПАНЕЛЬ",
  "workshop": "ВОРКШОП",
  "break": "ПЕРЕРВА",
  "networking": "НЕТВОРКІНГ"
}
```

#### `/app/frontend/src/locales/en.json`

**Локація:** Приблизно рядок 175, секція `schedule.types`

**ДО:**
```json
"types": {
  "speech": "SPEECH",
  "session": "SESSION",
  "keynote": "KEYNOTE",
  "panel": "PANEL",
  "workshop": "WORKSHOP",
  "break": "BREAK",
  "networking": "NETWORKING"
}
```

**ПІСЛЯ:**
```json
"types": {
  "registration": "REGISTRATION",
  "opening": "OPENING",
  "speech": "SPEECH",
  "presentation": "PRESENTATION",
  "session": "SESSION",
  "qa": "Q&A SESSION",
  "keynote": "KEYNOTE",
  "panel": "PANEL",
  "workshop": "WORKSHOP",
  "break": "BREAK",
  "networking": "NETWORKING"
}
```

---

## 2. Українська мова за замовчуванням

### 🎯 Що змінено:

Тепер сайт **завжди відкривається українською мовою** для всіх нових відвідувачів, незалежно від налаштувань браузера.

### 📂 Змінені файли:

#### `/app/frontend/src/i18n.js`

**ДО:**
```javascript
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

import ukTranslation from './locales/uk.json';
import enTranslation from './locales/en.json';

const resources = {
  uk: ukTranslation,
  en: enTranslation
};

i18n
  .use(LanguageDetector)  // ❌ Автоматично визначає мову браузера
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: 'uk',
    lng: localStorage.getItem('language') || 'uk',
    
    interpolation: {
      escapeValue: false
    },

    detection: {
      order: ['localStorage', 'navigator'],  // ❌ Використовує мову браузера
      caches: ['localStorage']
    }
  });

export default i18n;
```

**ПІСЛЯ:**
```javascript
import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
// ✅ Видалено LanguageDetector

import ukTranslation from './locales/uk.json';
import enTranslation from './locales/en.json';

const resources = {
  uk: ukTranslation,
  en: enTranslation
};

i18n
  .use(initReactI18next)  // ✅ Без автовизначення мови
  .init({
    resources,
    fallbackLng: 'uk',
    lng: localStorage.getItem('language') || 'uk',  // ✅ Завжди українська за замовчуванням
    
    interpolation: {
      escapeValue: false
    },

    // ✅ Тільки localStorage, без визначення мови браузера
    detection: {
      order: ['localStorage'],
      caches: ['localStorage']
    }
  });

export default i18n;
```

**Результат:**
- 🇺🇦 Нові користувачі бачать сайт українською
- 💾 Вибір мови зберігається в localStorage
- 🔄 Користувачі можуть перемкнутись на англійську

---

## 3. Покращення безпеки

### 🎯 Що додано:

Покращено захист конфіденційних даних та налаштовано правильну конфігурацію для production.

### 📂 Змінені/додані файли:

#### `/.gitignore`

**Додано:**
```gitignore
# Environment files (comprehensive coverage)
.env
.env.local
.env.development
.env.production
.env.test
backend/.env
frontend/.env
**/.env

*token.json*
*credentials.json*
```

**Результат:** `.env` файли з секретами НЕ потраплять в GitHub

#### `/app/backend/.env.example` (НОВИЙ ФАЙЛ)

```env
# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017
DB_NAME=kicrf_database

# CORS Configuration
# For production: use your domain
# For development: use * or specific origins
CORS_ORIGINS=*

# Admin Panel Authentication
# IMPORTANT: Change this token for production!
ADMIN_TOKEN=your_secure_admin_token_here

# File Upload Configuration (optional)
UPLOAD_DIR=/app/frontend/public/uploads
```

#### `/app/frontend/.env.example` (НОВИЙ ФАЙЛ)

```env
# Backend API URL
# Leave empty for relative URLs (same origin)
# For different domain: https://your-backend-domain.com
REACT_APP_BACKEND_URL=

# Development settings
WDS_SOCKET_PORT=3000
ENABLE_HEALTH_CHECK=false
```

#### `/app/backend/upload_routes.py`

**Рядок 10:**

**ДО:**
```python
UPLOAD_DIR = Path("/app/frontend/public/uploads")  # ❌ Hardcoded path
```

**ПІСЛЯ:**
```python
UPLOAD_DIR = Path(os.environ.get('UPLOAD_DIR', '/app/frontend/public/uploads'))  # ✅ Environment variable
```

---

## 4. Категоризація джерел трафіку

### 🎯 Що додано:

Система автоматично визначає звідки користувачі приходять на сайт:

- 🔍 **Пошукові системи**: Google, Bing, Yahoo, DuckDuckGo, Yandex
- 💬 **Соціальні мережі**: Twitter/X, Instagram, TikTok, Telegram, YouTube, Facebook
- 🔗 **Прямий трафік**: користувачі які вводять URL напряму
- 🌐 **Реферали**: інші зовнішні сайти

### 📂 Змінені файли:

1. `/app/frontend/src/utils/analytics.js` - додано функцію `categorizeTrafficSource()`
2. `/app/backend/analytics_routes.py` - додано категоризацію на сервері
3. `/app/frontend/src/components/AnalyticsDashboard.jsx` - додано візуалізацію

**Детальний код доступний в файлах проєкту.**

---

## Інструкції по застосуванню змін

### Для нових розробників:

1. **Клонуйте репозиторій:**
   ```bash
   git clone https://github.com/FOMOwiki/KICRF.git
   cd KICRF
   ```

2. **Створіть .env файли:**
   ```bash
   cp backend/.env.example backend/.env
   cp frontend/.env.example frontend/.env
   ```

3. **Відредагуйте .env файли** і додайте свої значення

4. **Встановіть залежності:**
   ```bash
   # Backend
   cd backend
   pip install -r requirements.txt
   
   # Frontend
   cd ../frontend
   yarn install
   ```

5. **Запустіть проєкт:**
   ```bash
   # Backend (в окремому терміналі)
   cd backend
   uvicorn server:app --reload --host 0.0.0.0 --port 8001
   
   # Frontend (в окремому терміналі)
   cd frontend
   yarn start
   ```

### Для оновлення існуючого коду:

1. **Застосуйте зміни з цього документу** до відповідних файлів
2. **Видаліть debug console.log** з AdminPanel.jsx (якщо є)
3. **Перевірте .gitignore** - переконайтесь що .env файли додані
4. **Створіть .env.example файли** якщо їх немає
5. **Запустіть lint:**
   ```bash
   # Python
   ruff check backend/
   
   # JavaScript
   cd frontend && npm run lint
   ```

---

## 🚀 Чеклист перед commit:

- [ ] Оновлено AdminPanel.jsx з новими типами подій
- [ ] Оновлено uk.json з українськими перекладами
- [ ] Оновлено en.json з англійськими перекладами
- [ ] Оновлено i18n.js (українська за замовчуванням)
- [ ] Оновлено .gitignore (додано .env)
- [ ] Створено .env.example файли
- [ ] Оновлено upload_routes.py (environment variable)
- [ ] Видалено всі debug console.log
- [ ] Перевірено lint (Python & JavaScript)
- [ ] Протестовано локально

---

## 📊 Статистика змін:

- **Файлів змінено:** 8
- **Файлів створено:** 3 (.env.example, LATEST_UPDATES.md)
- **Нових функцій:** 4 типи подій + категоризація трафіку
- **Покращень безпеки:** 3 (gitignore, env.example, environment variables)

---

## 🆘 Підтримка

При виникненні проблем:

1. Перевірте чи всі .env файли створені
2. Перевірте чи встановлені всі залежності
3. Перевірте логи в `/var/log/supervisor/` (для production)
4. Перевірте console браузера для frontend помилок

---

**Останнє оновлення:** 23.12.2025  
**Автор оновлень:** E1 Development Team  
**Контакти:** [KICRF Organizing Committee]
