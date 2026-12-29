import { computed } from 'vue'
import { useData } from 'vitepress'

interface Texts {
  question: string
  reject: string
  accept: string
  privacy: string
  privacyLink: string
  settings: string
  /** For a language whose pages no native speaker has checked. */
  notice?: { text: string; english: string; report: string }
}

const english: Texts = {
  question: 'May this site use Google Analytics? It sets cookies and tells us which pages are read. The site works the same without it.',
  reject: 'Reject',
  accept: 'Accept',
  privacy: 'Privacy',
  privacyLink: '/privacy',
  settings: 'Cookie settings'
}

// By the language tag of the page. A language without its own privacy page links to the English one and says so.
const translations: Record<string, Texts> = {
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
  },
  ja: {
    question: 'このサイトで Google アナリティクスを使用してもよろしいですか？ Cookie を設定し、どのページが読まれているかを知るために使います。拒否してもサイトは同じように使えます。',
    reject: '拒否',
    accept: '許可',
    privacy: 'プライバシー（英語）',
    privacyLink: '/privacy',
    settings: 'Cookie の設定',
    notice: { text: 'このページは AI が翻訳したもので、母語話者による確認はまだ済んでいません。', english: '英語のページを読む', report: '誤りを報告する' }
  },
  ko: {
    question: '이 사이트에서 Google Analytics를 사용해도 될까요? 쿠키를 설정하며, 어떤 페이지가 읽히는지 알려 줍니다. 거부해도 사이트는 똑같이 작동합니다.',
    reject: '거부',
    accept: '허용',
    privacy: '개인정보처리방침 (영어)',
    privacyLink: '/privacy',
    settings: '쿠키 설정',
    notice: { text: '이 페이지는 AI가 번역했으며 아직 원어민의 검토를 받지 않았습니다.', english: '영어 페이지 읽기', report: '오류 알리기' }
  },
  de: {
    question: 'Darf diese Website Google Analytics verwenden? Es setzt Cookies und zeigt uns, welche Seiten gelesen werden. Ohne funktioniert die Website genauso.',
    reject: 'Ablehnen',
    accept: 'Erlauben',
    privacy: 'Datenschutz (Englisch)',
    privacyLink: '/privacy',
    settings: 'Cookie-Einstellungen',
    notice: { text: 'Diese Seite wurde von einer KI übersetzt und noch nicht muttersprachlich geprüft.', english: 'Englische Seite lesen', report: 'Fehler melden' }
  },
  fr: {
    question: 'Ce site peut-il utiliser Google Analytics ? Il dépose des cookies et nous indique quelles pages sont lues. Le site fonctionne aussi bien sans.',
    reject: 'Refuser',
    accept: 'Autoriser',
    privacy: 'Confidentialité (en anglais)',
    privacyLink: '/privacy',
    settings: 'Paramètres des cookies',
    notice: { text: 'Cette page a été traduite par une IA et n’a pas encore été relue par un locuteur natif.', english: 'Lire la page en anglais', report: 'Signaler une erreur' }
  },
  es: {
    question: '¿Puede este sitio usar Google Analytics? Guarda cookies y nos indica qué páginas se leen. El sitio funciona igual sin él.',
    reject: 'Rechazar',
    accept: 'Permitir',
    privacy: 'Privacidad (en inglés)',
    privacyLink: '/privacy',
    settings: 'Configuración de cookies',
    notice: { text: 'Esta página la ha traducido una IA y todavía no la ha revisado un hablante nativo.', english: 'Leer la página en inglés', report: 'Informar de un error' }
  },
  'pt-BR': {
    question: 'Este site pode usar o Google Analytics? Ele grava cookies e nos mostra quais páginas são lidas. O site funciona da mesma forma sem ele.',
    reject: 'Recusar',
    accept: 'Permitir',
    privacy: 'Privacidade (em inglês)',
    privacyLink: '/privacy',
    settings: 'Configurações de cookies',
    notice: { text: 'Esta página foi traduzida por uma IA e ainda não foi revisada por um falante nativo.', english: 'Ler a página em inglês', report: 'Informar um erro' }
  },
  ru: {
    question: 'Разрешить этому сайту использовать Google Analytics? Он сохраняет файлы cookie и показывает нам, какие страницы читают. Без него сайт работает так же.',
    reject: 'Отклонить',
    accept: 'Разрешить',
    privacy: 'Конфиденциальность (на английском)',
    privacyLink: '/privacy',
    settings: 'Настройки cookie',
    notice: { text: 'Эту страницу перевёл ИИ, и носитель языка её ещё не проверил.', english: 'Читать страницу на английском', report: 'Сообщить об ошибке' }
  }
}

/** The texts of the site's own components in the language of the current page. */
export function useTexts() {
  const { lang } = useData()
  return computed(() => translations[lang.value] ?? english)
}
