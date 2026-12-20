import { computed } from 'vue'
import { useData } from 'vitepress'

const english = {
  question: 'May this site use Google Analytics? It sets cookies and tells us which pages are read. The site works the same without it.',
  reject: 'Reject',
  accept: 'Accept',
  privacy: 'Privacy',
  privacyLink: '/privacy',
  settings: 'Cookie settings'
}

// By the language tag of the page. A language without its own privacy page links to the English one and says so.
const translations: Record<string, typeof english> = {
  'zh-Hans': {
    question: '是否允许本站使用 Google Analytics？它会设置 Cookie，让我们了解哪些页面有人阅读。拒绝也不影响使用网站。',
    reject: '拒绝',
    accept: '允许',
    privacy: '隐私',
    privacyLink: '/zh-hans/privacy',
    settings: 'Cookie 设置'
  },
  'zh-Hant': {
    question: '是否允許本站使用 Google Analytics？它會設定 Cookie，讓我們了解哪些頁面有人閱讀。拒絕也不影響使用網站。',
    reject: '拒絕',
    accept: '允許',
    privacy: '隱私權',
    privacyLink: '/zh-hant/privacy',
    settings: 'Cookie 設定'
  }
}

/** The texts of the site's own components in the language of the current page. */
export function useTexts() {
  const { lang } = useData()
  return computed(() => translations[lang.value] ?? english)
}
