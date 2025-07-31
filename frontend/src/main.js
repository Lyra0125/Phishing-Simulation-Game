import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import en from 'element-plus/es/locale/lang/en'

// Import i18n config
import i18n from './i18n'

// Import Element Plus icons
import * as ElementPlusIconsVue from '@element-plus/icons-vue'

// Create Vue app
const app = createApp(App)

// Register all Element Plus icons
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(`ElIcon${key}`, component)
}

// Use Pinia for state management
const pinia = createPinia()
app.use(pinia)

// Use Vue Router
app.use(router)

// Use i18n
app.use(i18n)

// Use Element Plus with English language
app.use(ElementPlus, {
  locale: en
})

// Mount the app
app.mount('#app') 