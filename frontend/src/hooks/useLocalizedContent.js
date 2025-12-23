import { useTranslation } from 'react-i18next';

// Hook to get localized content from API data
export const useLocalizedContent = (item, field) => {
  const { i18n } = useTranslation();
  const currentLang = i18n.language;
  
  if (!item) return '';
  
  // Check if item has English field (field_en)
  const enField = `${field}_en`;
  
  // If English is selected and English field exists, use it
  if (currentLang === 'en' && item[enField]) {
    return item[enField];
  }
  
  // Otherwise use the default field (Ukrainian)
  return item[field] || '';
};

// Component to display localized text
export const LocalizedText = ({ item, field, fallback = '' }) => {
  const content = useLocalizedContent(item, field);
  return content || fallback;
};

export default useLocalizedContent;
