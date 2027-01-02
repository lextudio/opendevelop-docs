import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { dirname, posix, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme, type HeadConfig, type LocaleConfig } from 'vitepress'
import { languages, type Language } from './languages'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const repository = 'https://github.com/lextudio/opendevelop-docs'
const site = 'https://opendevelop.net'

// The pages about what the IDE can do, in the order of the sidebar.
const features = ['wpf-designer', 'windows-forms-designer', 'properties-pad', 'debugging', 'decompiler', 'csharp-scripts', 'mobile', 'mobile-and-web', 'sharpdevelop']

// Pages that GitHub shows but the site does not. README.md is the entry page on GitHub; index.md is the one of the site.
const excluded = ['README.md', 'CONTRIBUTING.md']

/** A Chinese, Japanese or Korean character or full-width punctuation. */
const eastAsian = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}\u3000-\u303f\uff00-\uffef]/u

const translations = Object.fromEntries(Object.entries(languages).filter(([folder]) => existsSync(resolve(root, folder, 'index.md'))))

/** The words of the English pages. */
const english = {
  features: 'Features', manual: 'User manual', extensibility: 'Extensibility', uiFramework: 'UI framework', history: 'History', apiReference: 'API reference',
  tutorials: 'Tutorials', howTo: 'How-to guides', setUp: 'Set up', writeCode: 'Write code', buildRunTest: 'Build, run and test', otherTools: 'Other tools',
  fixProblems: 'Fix problems', reference: 'Reference', explanation: 'Explanation', onlyEnglish: ''
}

/**
 * The sidebars of a language; '' is English. Each part is arranged by the Diataxis types (tutorials, how-to guides, reference,
 * explanation); see CONTRIBUTING.md. Only the sidebar groups pages by type: the files, and so the URLs, stay where they are.
 */
function sidebars(language: string, texts: typeof english): DefaultTheme.Sidebar {
  const prefix = language && `${language}/`
  const isTranslated = (page: string) => !language || existsSync(resolve(root, language, `${page}.md`))

  /** Entries for the pages of a folder, in the given order, with the heading of the page. The English page stands in for one that is not translated. */
  function pages(folder: string, ...names: string[]): DefaultTheme.SidebarItem[] {
    return names.map(name => {
      const page = `${folder}/${name}`
      const own = isTranslated(page)
      const path = own ? prefix + page : page
      const heading = /^# (.+?)(?: \{#[^}]*\})?$/m.exec(readFileSync(resolve(root, `${path}.md`), 'utf8'))![1]
      return { text: own ? heading : heading + texts.onlyEnglish, link: `/${path}` }
    })
  }

  /** The entry for the first page of a folder. */
  function first(folder: string, text: string): DefaultTheme.SidebarItem {
    return isTranslated(`${folder}/README`) || isTranslated(`${folder}/index`) ? { text, link: `/${prefix}${folder}/` } : { text: text + texts.onlyEnglish, link: `/${folder}/` }
  }

  /** The walkthroughs, which are generated, in the order of their list. */
  function walkthroughs(): DefaultTheme.SidebarItem {
    const list = readFileSync(resolve(root, 'manual/walkthroughs/_list.md'), 'utf8')
    const names = [...list.matchAll(/\((walkthroughs\/[^)]+)\.md\)/g)].map(match => match[1])
    return { ...pages('manual', 'walkthroughs')[0], collapsed: true, items: pages('manual', ...names) }
  }

  const groups: Record<string, DefaultTheme.SidebarItem[]> = {
    features: [{ ...first('features', texts.features), items: pages('features', ...features) }],
    manual: [
      first('manual', texts.manual),
      { text: texts.tutorials, items: [...pages('manual', 'first-project', 'several-projects'), walkthroughs()] },
      {
        text: texts.howTo,
        items: [
          { text: texts.setUp, collapsed: false, items: pages('manual', 'installation', 'web', 'web-server', 'appearance', 'windows', 'customizing', 'addins', 'extra-addins', 'html-intellisense', 'dockerfile') },
          { text: texts.writeCode, collapsed: false, items: pages('manual', 'projects', 'editor', 'bookmarks', 'chat', 'translator', 'translation-projects', 'search', 'packages', 'text-templates', 'designers', 'maui-designer', 'fsharp', 'vb-fsharp-desktop', 'cpp-projects', 'python', 'powershell') },
          { text: texts.buildRunTest, collapsed: false, items: pages('manual', 'building', 'problems', 'debugging', 'unit-testing', 'web-projects', 'android', 'android-apps', 'ios-apps', 'publishing', 'assemblies', 'ilspy') },
          { text: texts.otherTools, collapsed: false, items: pages('manual', 'git', 'github', 'terminal', 'interactive', 'google-cloud', 'azure-functions', 'aws-lambda', 'aspire') },
          { text: texts.fixProblems, collapsed: false, items: pages('manual', 'troubleshooting') }
        ]
      },
      { text: texts.reference, items: pages('manual', 'templates', 'shortcuts', 'options', 'start-page') },
      { text: texts.explanation, items: pages('manual', 'dotnet-sdks', 'workspace-trust', 'coloring') }
    ],
    extensibility: [
      first('extensibility', texts.extensibility),
      { text: texts.tutorials, items: pages('extensibility', 'getting-started') },
      { text: texts.howTo, items: pages('extensibility', 'commands', 'projects', 'editor', 'tool-windows', 'settings', 'publishing', 'from-addin-tree', 'from-visual-studio') },
      { text: texts.explanation, items: pages('extensibility', 'concepts') },
      { text: texts.apiReference + texts.onlyEnglish, link: '/extensibility/reference/', ...(language ? {} : { collapsed: true, items: reference() }) }
    ],
    'ui-framework': [
      first('ui-framework', texts.uiFramework),
      { text: texts.tutorials, items: pages('ui-framework', 'first-program') },
      { text: texts.howTo, items: pages('ui-framework', 'migrating', 'use-openavalon') },
      { text: texts.explanation, items: pages('ui-framework', 'openavalon') }
    ],
    devflow: [
      first('devflow', 'DevFlow'),
      { text: texts.howTo, items: pages('devflow', 'add-to-your-app', 'opendevelop') },
      { text: texts.reference, items: pages('devflow', 'http-api') }
    ],
    history: [{ ...first('history', texts.history), items: pages('history', 'sharpdevelop', 'opendevelop') }]
  }
  // A part without any translated page is read in English, where its own sidebar is.
  return Object.fromEntries(Object.entries(groups).filter(([folder]) => !language || existsSync(resolve(root, language, folder))).map(([folder, items]) => [`/${prefix}${folder}/`, items]))
}

/** The entry of a translated language: its navigation, its sidebars and the words of the theme. */
function locale(folder: string, texts: Language): LocaleConfig<DefaultTheme.Config>[string] {
  // The row at the top has no room to say that a part is in English; the menu below it has.
  function item(part: string, text: string, isInMenu = false) {
    const own = ['README.md', 'index.md'].some(file => existsSync(resolve(root, folder, part, file)))
    if (!own) return { text: isInMenu ? text + texts.onlyEnglish : text, link: `/${part}/` }
    return { text, link: `/${folder}/${part}/`, ...(isInMenu ? {} : { activeMatch: `^/${folder}/${part}/` }) }
  }
  const license = `${software.sameAs[0]}/blob/master`
  const hasPrivacy = existsSync(resolve(root, folder, 'privacy.md'))
  return {
    label: texts.label,
    lang: texts.lang,
    link: `/${folder}/`,
    description: texts.description,
    themeConfig: {
      nav: [
        item('features', texts.features),
        item('manual', texts.manual),
        item('extensibility', texts.extensibility),
        item('openavalon', 'OpenAvalon'),
        item('ui-framework', texts.uiFramework),
        {
          text: texts.more,
          items: [
            { text: texts.apiReference + texts.onlyEnglish, link: '/extensibility/reference/' },
            item('devflow', 'DevFlow', true),
            item('history', texts.history, true)
          ]
        },
        { text: texts.download, link: software.downloadUrl }
      ],
      sidebar: sidebars(folder, texts),
      outline: { level: [2, 3], label: texts.outline },
      docFooter: { prev: texts.previous, next: texts.next },
      editLink: { pattern: `${repository}/edit/master/:path`, text: texts.edit },
      darkModeSwitchLabel: texts.appearance,
      sidebarMenuLabel: texts.menu,
      returnToTopLabel: texts.toTop,
      footer: {
        message: `OpenDevelop${texts.colon}<a href="${license}/LICENSE">${texts.license}</a>${texts.and}<a href="${license}/THIRD-PARTY-NOTICES.md">${texts.notices}${texts.onlyEnglish}</a>${/^zh/.test(folder) ? '。' : '. '}<a href="${hasPrivacy ? `/${folder}` : ''}/privacy">${texts.privacy}${hasPrivacy ? '' : texts.onlyEnglish}</a>`,
        copyright
      },
      langMenuLabel: texts.languageMenu
    }
  }
}

function reference(): DefaultTheme.SidebarItem[] {
  return readdirSync(resolve(root, 'extensibility/reference'))
    .filter(file => file.startsWith('OpenDevelop.') && file.endsWith('.md'))
    .map(file => file.slice(0, -'.md'.length))
    .sort()
    .map(name => ({
      text: name.replace('OpenDevelop.Extensibility.', ''),
      link: `/extensibility/reference/${name}`
    }))
}

/**
 * The pages link to each other the way GitHub needs it. For the site, README.md becomes the index of its folder, and a link
 * to something that is not a page, such as a sample, goes to GitHub.
 */
function siteLink(href: string, page: string): string {
  if (/^([a-z]+:|#|\/)/i.test(href)) return href
  const [path, anchor] = href.split('#')
  const target = posix.join(posix.dirname(page), decodeURI(path)).replace(/\/$/, '')
  const suffix = anchor ? `#${anchor}` : ''
  if (target === 'README.md') return '/'
  if (target.endsWith('.md') && !excluded.includes(target)) return href.replace(/README\.md(?=#|$)/, 'index.md')
  const file = resolve(root, target)
  // A missing file is left as it is, so that the build reports it as a dead link.
  if (!existsSync(file)) return href
  return `${repository}/${statSync(file).isDirectory() ? 'tree' : 'blob'}/master/${target}${suffix}`
}

/** The text of a Markdown line without its markup. */
function plain(text: string): string {
  return text.replace(/!?\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*`]/g, '').replace(/\s+/g, ' ').trim()
}

/** The first paragraph of a page, for search results and link previews. A page can set its own `description` instead. */
function summary(file: string): string | undefined {
  const body = readFileSync(file, 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '').replace(/^```[\s\S]*?^```/gm, '')
  const paragraph = body.split(/\n\s*\n/).map(block => block.trim()).find(block => /^[\p{L}[`*]/u.test(block) && !/^\* /.test(block))
  if (!paragraph) return undefined
  const text = plain(paragraph)
  return text.length <= 160 ? text : `${text.slice(0, 157).replace(/\s+\S*$/, '')}...`
}

/** The texts of the search box in another language. */
function searchTexts(texts: Language) {
  return {
    translations: {
      button: { buttonText: texts.search, buttonAriaLabel: texts.search },
      modal: {
        displayDetails: texts.details, resetButtonTitle: texts.clear, backButtonTitle: texts.back, noResultsText: texts.noResults,
        footer: { selectText: texts.select, navigateText: texts.navigate, closeText: texts.close }
      }
    }
  }
}

/** The address of a page on the site, without the leading slash. */
function address(page: string): string {
  return page.replace(/(^|\/)(index|README)\.md$/, '$1').replace(/\.md$/, '')
}

const copyright = 'Copyright © 2026 <a href="https://lextudio.com">LeXtudio Inc.</a>'

const software = {
  '@context': 'https://schema.org',
  '@type': 'SoftwareApplication',
  name: 'OpenDevelop',
  description: 'A free, open-source IDE for C# and .NET with visual designers for WPF and Windows Forms',
  applicationCategory: 'DeveloperApplication',
  operatingSystem: 'Windows, macOS, Linux',
  url: `${site}/`,
  image: `${site}/social.jpg`,
  downloadUrl: 'https://github.com/lextudio/OpenDevelop/releases',
  license: 'https://github.com/lextudio/OpenDevelop/blob/master/LICENSE',
  sameAs: ['https://github.com/lextudio/OpenDevelop'],
  offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
  publisher: { '@type': 'Organization', name: 'LeXtudio Inc.', url: 'https://lextudio.com' }
}

export default defineConfig({
  title: 'OpenDevelop',
  description: 'A free, open-source IDE for C# and .NET on Windows, macOS and Linux',
  lang: 'en-US',
  cleanUrls: true,
  // The list of all pages goes into one file that the browser keeps; without this, every page has its own copy.
  metaChunk: true,
  head: [['link', { rel: 'icon', type: 'image/png', href: '/logo.png' }]],
  sitemap: { hostname: site },
  transformPageData(pageData) {
    if (pageData.description || !pageData.filePath) return
    const namespace = /^extensibility\/reference\/(OpenDevelop\..+)\.md$/.exec(pageData.filePath)?.[1]
    if (namespace) {
      pageData.description = `API reference of the ${namespace} namespace, for writing OpenDevelop add-ins.`
      return
    }
    const file = resolve(root, pageData.filePath)
    if (existsSync(file)) pageData.description = summary(file) ?? ''
  },
  // www.opendevelop.net serves the same pages; the canonical link names the address that search engines should show.
  transformHead({ pageData, title, description }) {
    if (pageData.isNotFound) return []
    const path = address(pageData.relativePath)
    const url = `${site}/${path}`
    const folder = path.split('/')[0]
    const translation = translations[folder]
    const english = translation ? path.slice(folder.length + 1) : path
    // The source file of the page in English, for example features/README.md.
    const source = translation ? pageData.filePath.slice(folder.length + 1) : pageData.filePath
    const versions = Object.keys(translations).filter(other => existsSync(resolve(root, other, source)))
    const isOpenAvalon = english === 'openavalon' || english.startsWith('openavalon/')
    return [
      ['link', { rel: 'canonical', href: url }],
      ...(isOpenAvalon ? [['link', { rel: 'icon', type: 'image/svg+xml', href: '/openavalon/mark.svg' }] as HeadConfig] : []),
      ...(versions.length > 0
        ? [['en', english], ...versions.map(other => [translations[other].lang, `${other}/${english}`]), ['x-default', english]]
            .map(([hreflang, target]): HeadConfig => ['link', { rel: 'alternate', hreflang, href: `${site}/${target}` }])
        : []),
      ['meta', { property: 'og:type', content: 'website' }],
      ['meta', { property: 'og:site_name', content: isOpenAvalon ? 'OpenAvalon' : 'OpenDevelop' }],
      ['meta', { property: 'og:locale', content: translation?.ogLocale ?? 'en_US' }],
      ['meta', { property: 'og:url', content: url }],
      ['meta', { property: 'og:title', content: title }],
      ['meta', { property: 'og:description', content: description }],
      ['meta', { property: 'og:image', content: `${site}/${isOpenAvalon ? 'openavalon/poster-preview184.png' : 'social.jpg'}` }],
      ['meta', { property: 'og:image:width', content: isOpenAvalon ? '2400' : '1200' }],
      ['meta', { property: 'og:image:height', content: isOpenAvalon ? '1500' : '600' }],
      ['meta', { property: 'og:image:alt', content: isOpenAvalon ? (translation?.posterAlt ?? 'OpenAvalon showcase across desktop, mobile and the web') : 'OpenDevelop, the .NET workbench' }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
      ...(english === '' ? [['script', { type: 'application/ld+json' }, JSON.stringify(software)] as HeadConfig] : [])
    ]
  },
  srcExclude: [...excluded, '**/_*.md', 'artifacts/**', 'tests/**', 'tmp/**', 'extensibility/samples/**', 'ui-framework/samples/**', 'scripts/**'],
  rewrites: id => id.replace(/README\.md$/, 'index.md'),
  locales: {
    root: { label: 'English', lang: 'en-US' },
    ...Object.fromEntries(Object.entries(translations).map(([folder, texts]) => [folder, locale(folder, texts)]))
  },
  markdown: {
    // The same anchors as on GitHub, so that links between the pages work in both places.
    anchor: { slugify: text => text.trim().toLowerCase().replace(/[^\p{L}\p{N}\p{M}_\- ]/gu, '').replace(/ /g, '-') },
    config(md) {
      // CommonMark takes the ** in "**標題。**文字" for text, because a letter follows the punctuation. Chinese and Japanese have no space there, and Korean adds its particles.
      const State = md.inline.State.prototype
      const scanDelims = State.scanDelims
      State.scanDelims = function (start, canSplitWord) {
        const run = scanDelims.call(this, start, canSplitWord)
        if (this.src[start] !== '*') return run
        const before = this.src[start - 1] ?? ' '
        const after = this.src[start + run.length] ?? ' '
        if (eastAsian.test(before) || eastAsian.test(after)) {
          run.can_open ||= /\S/.test(after)
          run.can_close ||= /\S/.test(before)
        }
        return run
      }
      md.core.ruler.push('site-links', state => {
        // VitePress also renders the title of a page, without saying which page it is.
        const file = state.env.realPath ?? state.env.path
        if (!file) return
        const page = posix.relative(root, file)
        for (const token of state.tokens.flatMap(block => block.children ?? []))
          if (token.type === 'link_open') token.attrSet('href', siteLink(token.attrGet('href')!, page))
      })
    }
  },
  themeConfig: {
    logo: '/logo.png',
    // Only some pages are translated, so the language menu goes to the first page of a language.
    i18nRouting: false,
    nav: [
      { text: 'Features', link: '/features/', activeMatch: '^/features/' },
      { text: 'Manual', link: '/manual/', activeMatch: '^/manual/' },
      { text: 'Extensibility', link: '/extensibility/', activeMatch: '^/extensibility/(?!reference)' },
      { text: 'OpenAvalon', link: '/openavalon/', activeMatch: '^/openavalon/' },
      { text: 'UI framework', link: '/ui-framework/', activeMatch: '^/ui-framework/' },
      {
        text: 'More',
        items: [
          { text: 'API reference', link: '/extensibility/reference/', activeMatch: '^/extensibility/reference/' },
          { text: 'DevFlow', link: '/devflow/', activeMatch: '^/devflow/' },
          { text: 'History', link: '/history/', activeMatch: '^/history/' }
        ]
      },
      { text: 'Download', link: 'https://github.com/lextudio/OpenDevelop/releases' }
    ],
    sidebar: sidebars('', english),
    outline: { level: [2, 3] },
    search: {
      provider: 'local',
      options: {
        locales: Object.fromEntries(Object.entries(translations).map(([folder, texts]) => [folder, searchTexts(texts)]))
      }
    },
    editLink: { pattern: `${repository}/edit/master/:path`, text: 'Edit this page on GitHub' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lextudio/OpenDevelop' }],
    footer: { message: 'OpenDevelop: <a href="https://github.com/lextudio/OpenDevelop/blob/master/LICENSE">License</a> and <a href="https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md">third-party notices</a>. <a href="/privacy">Privacy</a>', copyright }
  }
})
