import { h } from 'vue'
import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import './openavalon.css'
import './navigation.css'
import CookieNotice from './CookieNotice.vue'
import CookieSettings from './CookieSettings.vue'
import PageLinks from './PageLinks.vue'
import TranslationNotice from './TranslationNotice.vue'

export default {
  extends: DefaultTheme,
  Layout: () => h(DefaultTheme.Layout, null, {
    'doc-before': () => h(TranslationNotice),
    'home-hero-before': () => h(TranslationNotice),
    'doc-after': () => h(PageLinks),
    'layout-bottom': () => h(CookieNotice)
  }),
  enhanceApp({ app }) {
    // For privacy.md.
    app.component('CookieSettings', CookieSettings)
  }
} satisfies Theme
