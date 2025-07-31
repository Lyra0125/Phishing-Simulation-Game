import { createI18n } from 'vue-i18n'
import messages from './locales'

// Always use English as the default language
const defaultLanguage = 'en'

// Create i18n instance
const i18n = createI18n({
  legacy: false, // Use composition API
  locale: defaultLanguage,
  fallbackLocale: 'en',
  messages
})

// Export i18n instance
export default i18n

// Export language setter (will always set to English)
export function setLanguage() {
  // Force English language
  i18n.global.locale.value = 'en'
  localStorage.setItem('language', 'en')
  return 'en'
} 