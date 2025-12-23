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
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: 'uk',
    lng: localStorage.getItem('language') || 'uk', // Default to Ukrainian
    
    interpolation: {
      escapeValue: false
    },

    // Disable automatic language detection to always start with Ukrainian
    detection: {
      order: ['localStorage'], // Only use localStorage, ignore browser language
      caches: ['localStorage']
    }
  });

export default i18n;
