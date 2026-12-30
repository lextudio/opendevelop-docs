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
  },
  it: {
    question: 'Questo sito può usare Google Analytics? Salva cookie e ci indica quali pagine vengono lette. Senza, il sito funziona allo stesso modo.',
    reject: 'Rifiuta',
    accept: 'Consenti',
    privacy: 'Privacy (in inglese)',
    privacyLink: '/privacy',
    settings: 'Impostazioni dei cookie',
    notice: { text: 'Questa pagina è stata tradotta da un’IA e non è ancora stata controllata da un madrelingua.', english: 'Leggi la pagina in inglese', report: 'Segnala un errore' }
  },
  'pt-PT': {
    question: 'Este site pode utilizar o Google Analytics? Guarda cookies e indica-nos que páginas são lidas. O site funciona da mesma forma sem ele.',
    reject: 'Recusar',
    accept: 'Permitir',
    privacy: 'Privacidade (em inglês)',
    privacyLink: '/privacy',
    settings: 'Definições de cookies',
    notice: { text: 'Esta página foi traduzida por uma IA e ainda não foi revista por um falante nativo.', english: 'Ler a página em inglês', report: 'Comunicar um erro' }
  },
  'es-MX': {
    question: '¿Puede este sitio usar Google Analytics? Guarda cookies y nos indica qué páginas se leen. El sitio funciona igual sin él.',
    reject: 'Rechazar',
    accept: 'Permitir',
    privacy: 'Privacidad (en inglés)',
    privacyLink: '/privacy',
    settings: 'Configuración de cookies',
    notice: { text: 'Esta página la tradujo una IA y todavía no la ha revisado un hablante nativo.', english: 'Leer la página en inglés', report: 'Reportar un error' }
  },
  nl: {
    question: 'Mag deze site Google Analytics gebruiken? Het plaatst cookies en laat ons zien welke pagina’s worden gelezen. Zonder werkt de site net zo goed.',
    reject: 'Weigeren',
    accept: 'Toestaan',
    privacy: 'Privacy (Engels)',
    privacyLink: '/privacy',
    settings: 'Cookie-instellingen',
    notice: { text: 'Deze pagina is door AI vertaald en nog niet door een moedertaalspreker gecontroleerd.', english: 'De Engelse pagina lezen', report: 'Een fout melden' }
  },
  sv: {
    question: 'Får den här webbplatsen använda Google Analytics? Det sparar cookies och visar oss vilka sidor som läses. Webbplatsen fungerar likadant utan det.',
    reject: 'Neka',
    accept: 'Tillåt',
    privacy: 'Sekretess (på engelska)',
    privacyLink: '/privacy',
    settings: 'Cookieinställningar',
    notice: { text: 'Den här sidan har översatts av AI och har ännu inte granskats av någon med svenska som modersmål.', english: 'Läs sidan på engelska', report: 'Rapportera ett fel' }
  },
  no: {
    question: 'Kan dette nettstedet bruke Google Analytics? Det lagrer informasjonskapsler og viser oss hvilke sider som blir lest. Nettstedet fungerer like godt uten.',
    reject: 'Avvis',
    accept: 'Tillat',
    privacy: 'Personvern (på engelsk)',
    privacyLink: '/privacy',
    settings: 'Innstillinger for informasjonskapsler',
    notice: { text: 'Denne siden er oversatt av KI og er ennå ikke kontrollert av noen med norsk som morsmål.', english: 'Les siden på engelsk', report: 'Meld fra om en feil' }
  },
  fi: {
    question: 'Saako tämä sivusto käyttää Google Analyticsia? Se tallentaa evästeitä ja kertoo meille, mitä sivuja luetaan. Sivusto toimii samalla tavalla ilman sitä.',
    reject: 'Hylkää',
    accept: 'Salli',
    privacy: 'Tietosuoja (englanniksi)',
    privacyLink: '/privacy',
    settings: 'Evästeasetukset',
    notice: { text: 'Tekoäly on kääntänyt tämän sivun, eikä kukaan suomea äidinkielenään puhuva ole vielä tarkistanut sitä.', english: 'Lue sivu englanniksi', report: 'Ilmoita virheestä' }
  },
  pl: {
    question: 'Czy ta witryna może używać usługi Google Analytics? Zapisuje ona pliki cookie i pokazuje nam, które strony są czytane. Bez niej witryna działa tak samo.',
    reject: 'Odrzuć',
    accept: 'Zezwól',
    privacy: 'Prywatność (po angielsku)',
    privacyLink: '/privacy',
    settings: 'Ustawienia plików cookie',
    notice: { text: 'Tę stronę przetłumaczyła sztuczna inteligencja, a rodzimy użytkownik języka jeszcze jej nie sprawdził.', english: 'Przeczytaj stronę po angielsku', report: 'Zgłoś błąd' }
  },
  cs: {
    question: 'Smí tento web používat Google Analytics? Ukládá soubory cookie a ukazuje nám, které stránky se čtou. Web bez něj funguje stejně.',
    reject: 'Odmítnout',
    accept: 'Povolit',
    privacy: 'Ochrana osobních údajů (anglicky)',
    privacyLink: '/privacy',
    settings: 'Nastavení souborů cookie',
    notice: { text: 'Tuto stránku přeložila umělá inteligence a rodilý mluvčí ji zatím nezkontroloval.', english: 'Číst stránku anglicky', report: 'Nahlásit chybu' }
  },
  hu: {
    question: 'Használhatja ez a webhely a Google Analytics szolgáltatást? Sütiket ment, és megmutatja nekünk, mely oldalakat olvassák. A webhely nélküle is ugyanúgy működik.',
    reject: 'Elutasítás',
    accept: 'Engedélyezés',
    privacy: 'Adatvédelem (angolul)',
    privacyLink: '/privacy',
    settings: 'Sütibeállítások',
    notice: { text: 'Ezt az oldalt mesterséges intelligencia fordította, és anyanyelvi beszélő még nem ellenőrizte.', english: 'Az oldal olvasása angolul', report: 'Hiba bejelentése' }
  },
  ro: {
    question: 'Poate acest site să folosească Google Analytics? Salvează module cookie și ne arată ce pagini sunt citite. Site-ul funcționează la fel și fără el.',
    reject: 'Refuzați',
    accept: 'Permiteți',
    privacy: 'Confidențialitate (în engleză)',
    privacyLink: '/privacy',
    settings: 'Setări pentru module cookie',
    notice: { text: 'Această pagină a fost tradusă de AI și nu a fost încă verificată de un vorbitor nativ.', english: 'Citiți pagina în engleză', report: 'Raportați o greșeală' }
  },
  tr: {
    question: 'Bu site Google Analytics kullanabilir mi? Tanımlama bilgileri kaydeder ve hangi sayfaların okunduğunu bize gösterir. Site onsuz da aynı şekilde çalışır.',
    reject: 'Reddet',
    accept: 'İzin ver',
    privacy: 'Gizlilik (İngilizce)',
    privacyLink: '/privacy',
    settings: 'Tanımlama bilgisi ayarları',
    notice: { text: 'Bu sayfa yapay zekâ tarafından çevrildi ve anadili Türkçe olan biri tarafından henüz denetlenmedi.', english: 'Sayfayı İngilizce oku', report: 'Hata bildir' }
  }
}

/** The texts of the site's own components in the language of the current page. */
export function useTexts() {
  const { lang } = useData()
  return computed(() => translations[lang.value] ?? english)
}
