import { ref } from 'vue'

const tagManager = 'GTM-PLJKKWDF'
const key = 'analytics-consent'

type Choice = 'accepted' | 'rejected'

/** Whether the notice that asks for the choice is visible. */
export const asking = ref(false)

function stored(): string | null {
  // Reading fails if the browser blocks site data. Then there is no consent.
  try { return localStorage.getItem(key) } catch { return null }
}

/** Google Tag Manager, which loads Google Analytics. Nothing may call this before the visitor has accepted. */
function load() {
  // Local and preview copies of the site stay out of the statistics.
  if (!/(^|\.)opendevelop\.net$/.test(location.hostname)) return
  const layer = ((window as any).dataLayer ??= [])
  layer.push({ 'gtm.start': Date.now(), event: 'gtm.js' })
  const script = document.createElement('script')
  script.async = true
  script.src = `https://www.googletagmanager.com/gtm.js?id=${tagManager}`
  document.head.append(script)
}

function deleteCookies() {
  for (const name of document.cookie.split('; ').map(cookie => cookie.split('=')[0]))
    if (name === '_ga' || name.startsWith('_ga_'))
      for (const domain of ['', '; domain=opendevelop.net'])
        document.cookie = `${name}=; path=/; max-age=0${domain}`
}

/** Call this once for each page load. */
export function start() {
  const choice = stored()
  if (choice === 'accepted') load()
  else {
    // Also removes the cookies of visits before there was a choice.
    deleteCookies()
    asking.value = choice !== 'rejected'
  }
}

export function choose(choice: Choice) {
  const before = stored()
  try { localStorage.setItem(key, choice) } catch { /* The notice comes back on the next visit. */ }
  asking.value = false
  if (choice === before) return
  if (choice === 'accepted') load()
  else if (before === 'accepted') {
    // Only a new page load stops the scripts of Google that already run.
    deleteCookies()
    location.reload()
  }
}
