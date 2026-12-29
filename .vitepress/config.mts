import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { dirname, posix, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme, type HeadConfig } from 'vitepress'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const repository = 'https://github.com/lextudio/opendevelop-docs'
const site = 'https://opendevelop.net'

// The pages about what the IDE can do, in the order of the sidebar.
const features = ['wpf-designer', 'windows-forms-designer', 'properties-pad', 'debugging', 'decompiler', 'csharp-scripts', 'mobile', 'mobile-and-web', 'sharpdevelop']

// Pages that GitHub shows but the site does not. README.md is the entry page on GitHub; index.md is the one of the site.
const excluded = ['README.md', 'CONTRIBUTING.md']

/** A Chinese character or full-width punctuation. */
const chinese = /[\p{Script=Han}\u3000-\u303f\uff00-\uffef]/u

/** Sidebar entries for the pages of a folder, in the given order. The text is the heading of the page, without its anchor. */
function pages(folder: string, ...names: string[]): DefaultTheme.SidebarItem[] {
  return names.map(name => ({
    text: /^# (.+?)(?: \{#[^}]*\})?$/m.exec(readFileSync(resolve(root, folder, `${name}.md`), 'utf8'))![1],
    link: `/${folder}/${name}`
  }))
}

/** The walkthroughs, which are generated, in the order of their list. */
function walkthroughs(folder: string): DefaultTheme.SidebarItem {
  const list = readFileSync(resolve(root, folder, 'walkthroughs/_list.md'), 'utf8')
  const names = [...list.matchAll(/\((walkthroughs\/[^)]+)\.md\)/g)].map(match => match[1])
  return { ...pages(folder, 'walkthroughs')[0], collapsed: true, items: pages(folder, ...names) }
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
function searchTexts(search: string, reset: string, noResults: string, [select, navigate, close]: string[], details: string, back: string) {
  return {
    translations: {
      button: { buttonText: search, buttonAriaLabel: search },
      modal: {
        displayDetails: details, resetButtonTitle: reset, backButtonTitle: back, noResultsText: noResults,
        footer: { selectText: select, navigateText: navigate, closeText: close }
      }
    }
  }
}

/** The address of a page on the site, without the leading slash. */
function address(page: string): string {
  return page.replace(/(^|\/)(index|README)\.md$/, '$1').replace(/\.md$/, '')
}

/**
 * The languages of the site besides English, which is at the root: the folder, and so the first part of the address, with
 * its language tag and Open Graph locale. A new language also needs its entry under `locales`.
 */
const translations: Record<string, { lang: string; ogLocale: string }> = {
  'zh-hans': { lang: 'zh-Hans', ogLocale: 'zh_CN' },
  'zh-hant': { lang: 'zh-Hant', ogLocale: 'zh_TW' }
}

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
      ['meta', { property: 'og:image:alt', content: isOpenAvalon ? (folder === 'zh-hans' ? 'OpenAvalon 桌面、移动端和 Web 展示' : folder === 'zh-hant' ? 'OpenAvalon 桌面、行動裝置和 Web 展示' : 'OpenAvalon showcase across desktop, mobile and the web') : 'OpenDevelop, the .NET workbench' }],
      ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
      ...(english === '' ? [['script', { type: 'application/ld+json' }, JSON.stringify(software)] as HeadConfig] : [])
    ]
  },
  srcExclude: [...excluded, '**/_*.md', 'artifacts/**', 'tmp/**', 'extensibility/samples/**', 'ui-framework/samples/**', 'scripts/**'],
  rewrites: id => id.replace(/README\.md$/, 'index.md'),
  locales: {
    root: { label: 'English', lang: 'en-US' },
    'zh-hans': {
      label: '简体中文',
      lang: translations['zh-hans'].lang,
      link: '/zh-hans/',
      description: '免费开源的 C# 和 .NET 集成开发环境，支持 Windows、macOS 和 Linux',
      themeConfig: {
        nav: [
          { text: '功能', link: '/zh-hans/features/', activeMatch: '^/zh-hans/features/' },
          { text: '用户手册', link: '/zh-hans/manual/', activeMatch: '^/zh-hans/manual/' },
          { text: '扩展开发', link: '/zh-hans/extensibility/', activeMatch: '^/zh-hans/extensibility/' },
          { text: 'OpenAvalon', link: '/zh-hans/openavalon/', activeMatch: '^/zh-hans/openavalon/' },
          { text: 'UI 框架', link: '/zh-hans/ui-framework/', activeMatch: '^/zh-hans/ui-framework/' },
          {
            text: '更多',
            items: [
              { text: 'API 参考（英文）', link: '/extensibility/reference/' },
              { text: 'DevFlow', link: '/zh-hans/devflow/' },
              { text: '历史', link: '/zh-hans/history/' }
            ]
          },
          { text: '下载', link: 'https://github.com/lextudio/OpenDevelop/releases' }
        ],
        sidebar: {
          '/zh-hans/features/': [
            { text: '功能', link: '/zh-hans/features/', items: pages('zh-hans/features', ...features) }
          ],
          '/zh-hans/manual/': [
            { text: '用户手册', link: '/zh-hans/manual/' },
            { text: '教程', items: [...pages('zh-hans/manual', 'first-project', 'several-projects'), walkthroughs('zh-hans/manual')] },
            {
              text: '操作指南',
              items: [
                { text: '安装与设置', collapsed: false, items: pages('zh-hans/manual', 'installation', 'web', 'web-server', 'appearance', 'windows', 'addins', 'extra-addins', 'html-intellisense', 'dockerfile') },
                { text: '编写代码', collapsed: false, items: pages('zh-hans/manual', 'projects', 'editor', 'bookmarks', 'chat', 'translator', 'translation-projects', 'search', 'packages', 'text-templates', 'designers', 'fsharp', 'vb-fsharp-desktop', 'cpp-projects') },
                { text: '生成、运行和测试', collapsed: false, items: pages('zh-hans/manual', 'building', 'problems', 'debugging', 'unit-testing', 'web-projects', 'android', 'android-apps', 'ios-apps', 'assemblies', 'ilspy') },
                { text: '其他工具', collapsed: false, items: pages('zh-hans/manual', 'git', 'github', 'terminal', 'interactive', 'google-cloud', 'azure-functions', 'aws-lambda', 'aspire') },
                { text: '解决问题', collapsed: false, items: pages('zh-hans/manual', 'troubleshooting') }
              ]
            },
            { text: '参考', items: pages('zh-hans/manual', 'templates', 'shortcuts', 'options', 'start-page') },
            { text: '原理说明', items: pages('zh-hans/manual', 'dotnet-sdks', 'workspace-trust', 'coloring') }
          ],
          '/zh-hans/extensibility/': [
            { text: '扩展开发', link: '/zh-hans/extensibility/' },
            { text: '教程', items: pages('zh-hans/extensibility', 'getting-started') },
            { text: '操作指南', items: pages('zh-hans/extensibility', 'commands', 'projects', 'editor', 'tool-windows', 'settings', 'publishing', 'from-addin-tree', 'from-visual-studio') },
            { text: '原理说明', items: pages('zh-hans/extensibility', 'concepts') },
            { text: 'API 参考（英文）', link: '/extensibility/reference/' }
          ],
          '/zh-hans/ui-framework/': [
            { text: 'UI 框架', link: '/zh-hans/ui-framework/' },
            { text: '教程', items: pages('zh-hans/ui-framework', 'first-program') },
            { text: '操作指南', items: pages('zh-hans/ui-framework', 'migrating', 'use-openavalon') },
            { text: '原理说明', items: pages('zh-hans/ui-framework', 'openavalon') }
          ],
          '/zh-hans/devflow/': [
            { text: 'DevFlow', link: '/zh-hans/devflow/' },
            { text: '操作指南', items: pages('zh-hans/devflow', 'add-to-your-app', 'opendevelop') },
            { text: '参考', items: pages('zh-hans/devflow', 'http-api') }
          ],
          '/zh-hans/history/': [
            { text: '历史', link: '/zh-hans/history/', items: pages('zh-hans/history', 'sharpdevelop', 'opendevelop') }
          ]
        },
        outline: { level: [2, 3], label: '本页内容' },
        docFooter: { prev: '上一页', next: '下一页' },
        editLink: { pattern: `${repository}/edit/master/:path`, text: '在 GitHub 上编辑此页' },
        darkModeSwitchLabel: '外观',
        sidebarMenuLabel: '菜单',
        returnToTopLabel: '回到顶部',
        footer: {
          message: 'OpenDevelop：<a href="https://github.com/lextudio/OpenDevelop/blob/master/LICENSE">许可证</a>和<a href="https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md">第三方声明（英文）</a>。<a href="/zh-hans/privacy">隐私</a>',
          copyright: 'Copyright © 2026 <a href="https://lextudio.com">LeXtudio Inc.</a>'
        },
        langMenuLabel: '切换语言'
      }
    },
    'zh-hant': {
      label: '繁體中文',
      lang: translations['zh-hant'].lang,
      link: '/zh-hant/',
      description: '免費開源的 C# 與 .NET 整合式開發環境，支援 Windows、macOS 和 Linux',
      themeConfig: {
        nav: [
          { text: '功能', link: '/zh-hant/features/', activeMatch: '^/zh-hant/features/' },
          { text: '使用手冊', link: '/zh-hant/manual/', activeMatch: '^/zh-hant/manual/' },
          { text: '擴充開發', link: '/zh-hant/extensibility/', activeMatch: '^/zh-hant/extensibility/' },
          { text: 'OpenAvalon', link: '/zh-hant/openavalon/', activeMatch: '^/zh-hant/openavalon/' },
          { text: 'UI 框架', link: '/zh-hant/ui-framework/', activeMatch: '^/zh-hant/ui-framework/' },
          {
            text: '更多',
            items: [
              { text: 'API 參考（英文）', link: '/extensibility/reference/' },
              { text: 'DevFlow', link: '/zh-hant/devflow/' },
              { text: '歷史', link: '/zh-hant/history/' }
            ]
          },
          { text: '下載', link: 'https://github.com/lextudio/OpenDevelop/releases' }
        ],
        sidebar: {
          '/zh-hant/features/': [
            { text: '功能', link: '/zh-hant/features/', items: pages('zh-hant/features', ...features) }
          ],
          '/zh-hant/manual/': [
            { text: '使用手冊', link: '/zh-hant/manual/' },
            { text: '教學', items: [...pages('zh-hant/manual', 'first-project', 'several-projects'), walkthroughs('zh-hant/manual')] },
            {
              text: '操作指南',
              items: [
                { text: '安裝與設定', collapsed: false, items: pages('zh-hant/manual', 'installation', 'web', 'web-server', 'appearance', 'windows', 'addins', 'extra-addins', 'html-intellisense', 'dockerfile') },
                { text: '撰寫程式碼', collapsed: false, items: pages('zh-hant/manual', 'projects', 'editor', 'bookmarks', 'chat', 'translator', 'translation-projects', 'search', 'packages', 'text-templates', 'designers', 'fsharp', 'vb-fsharp-desktop', 'cpp-projects') },
                { text: '建置、執行與測試', collapsed: false, items: pages('zh-hant/manual', 'building', 'problems', 'debugging', 'unit-testing', 'web-projects', 'android', 'android-apps', 'ios-apps', 'assemblies', 'ilspy') },
                { text: '其他工具', collapsed: false, items: pages('zh-hant/manual', 'git', 'github', 'terminal', 'interactive', 'google-cloud', 'azure-functions', 'aws-lambda', 'aspire') },
                { text: '解決問題', collapsed: false, items: pages('zh-hant/manual', 'troubleshooting') }
              ]
            },
            { text: '參考', items: pages('zh-hant/manual', 'templates', 'shortcuts', 'options', 'start-page') },
            { text: '原理說明', items: pages('zh-hant/manual', 'dotnet-sdks', 'workspace-trust', 'coloring') }
          ],
          '/zh-hant/extensibility/': [
            { text: '擴充開發', link: '/zh-hant/extensibility/' },
            { text: '教學', items: pages('zh-hant/extensibility', 'getting-started') },
            { text: '操作指南', items: pages('zh-hant/extensibility', 'commands', 'projects', 'editor', 'tool-windows', 'settings', 'publishing', 'from-addin-tree', 'from-visual-studio') },
            { text: '原理說明', items: pages('zh-hant/extensibility', 'concepts') },
            { text: 'API 參考（英文）', link: '/extensibility/reference/' }
          ],
          '/zh-hant/ui-framework/': [
            { text: 'UI 框架', link: '/zh-hant/ui-framework/' },
            { text: '教學', items: pages('zh-hant/ui-framework', 'first-program') },
            { text: '操作指南', items: pages('zh-hant/ui-framework', 'migrating', 'use-openavalon') },
            { text: '原理說明', items: pages('zh-hant/ui-framework', 'openavalon') }
          ],
          '/zh-hant/devflow/': [
            { text: 'DevFlow', link: '/zh-hant/devflow/' },
            { text: '操作指南', items: pages('zh-hant/devflow', 'add-to-your-app', 'opendevelop') },
            { text: '參考', items: pages('zh-hant/devflow', 'http-api') }
          ],
          '/zh-hant/history/': [
            { text: '歷史', link: '/zh-hant/history/', items: pages('zh-hant/history', 'sharpdevelop', 'opendevelop') }
          ]
        },
        outline: { level: [2, 3], label: '本頁內容' },
        docFooter: { prev: '上一頁', next: '下一頁' },
        editLink: { pattern: `${repository}/edit/master/:path`, text: '在 GitHub 上編輯此頁' },
        darkModeSwitchLabel: '外觀',
        sidebarMenuLabel: '功能表',
        returnToTopLabel: '回到頂端',
        footer: {
          message: 'OpenDevelop：<a href="https://github.com/lextudio/OpenDevelop/blob/master/LICENSE">授權條款</a>與<a href="https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md">第三方聲明（英文）</a>。<a href="/zh-hant/privacy">隱私權</a>',
          copyright: 'Copyright © 2026 <a href="https://lextudio.com">LeXtudio Inc.</a>'
        },
        langMenuLabel: '切換語言'
      }
    }
  },
  markdown: {
    // The same anchors as on GitHub, so that links between the pages work in both places.
    anchor: { slugify: text => text.trim().toLowerCase().replace(/[^\p{L}\p{N}\p{M}_\- ]/gu, '').replace(/ /g, '-') },
    config(md) {
      // CommonMark takes the ** in "**標題。**文字" for text, because a letter follows the punctuation. Chinese has no space there.
      const State = md.inline.State.prototype
      const scanDelims = State.scanDelims
      State.scanDelims = function (start, canSplitWord) {
        const run = scanDelims.call(this, start, canSplitWord)
        if (this.src[start] !== '*') return run
        const before = this.src[start - 1] ?? ' '
        const after = this.src[start + run.length] ?? ' '
        if (chinese.test(before) || chinese.test(after)) {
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
    // Each part is arranged by the Diataxis types (tutorials, how-to guides, reference, explanation); see CONTRIBUTING.md.
    // Only the sidebar groups pages by type: the files, and so the URLs, stay where they are.
    sidebar: {
      '/features/': [
        { text: 'Features', link: '/features/', items: pages('features', ...features) }
      ],
      '/manual/': [
        { text: 'User manual', link: '/manual/' },
        { text: 'Tutorials', items: [...pages('manual', 'first-project', 'several-projects'), walkthroughs('manual')] },
        {
          text: 'How-to guides',
          items: [
            { text: 'Set up', collapsed: false, items: pages('manual', 'installation', 'web', 'web-server', 'appearance', 'windows', 'addins', 'extra-addins', 'html-intellisense', 'dockerfile') },
            { text: 'Write code', collapsed: false, items: pages('manual', 'projects', 'editor', 'bookmarks', 'chat', 'translator', 'translation-projects', 'search', 'packages', 'text-templates', 'designers', 'fsharp', 'vb-fsharp-desktop', 'cpp-projects') },
            { text: 'Build, run and test', collapsed: false, items: pages('manual', 'building', 'problems', 'debugging', 'unit-testing', 'web-projects', 'android', 'android-apps', 'ios-apps', 'assemblies', 'ilspy') },
            { text: 'Other tools', collapsed: false, items: pages('manual', 'git', 'github', 'terminal', 'interactive', 'google-cloud', 'azure-functions', 'aws-lambda', 'aspire') },
            { text: 'Fix problems', collapsed: false, items: pages('manual', 'troubleshooting') }
          ]
        },
        { text: 'Reference', items: pages('manual', 'templates', 'shortcuts', 'options', 'start-page') },
        { text: 'Explanation', items: pages('manual', 'dotnet-sdks', 'workspace-trust', 'coloring') }
      ],
      '/extensibility/': [
        { text: 'Extensibility', link: '/extensibility/' },
        { text: 'Tutorials', items: pages('extensibility', 'getting-started') },
        { text: 'How-to guides', items: pages('extensibility', 'commands', 'projects', 'editor', 'tool-windows', 'settings', 'publishing', 'from-addin-tree', 'from-visual-studio') },
        { text: 'Explanation', items: pages('extensibility', 'concepts') },
        { text: 'API reference', link: '/extensibility/reference/', collapsed: true, items: reference() }
      ],
      '/ui-framework/': [
        { text: 'UI framework', link: '/ui-framework/' },
        { text: 'Tutorials', items: pages('ui-framework', 'first-program') },
        { text: 'How-to guides', items: pages('ui-framework', 'migrating', 'use-openavalon') },
        { text: 'Explanation', items: pages('ui-framework', 'openavalon') }
      ],
      '/devflow/': [
        { text: 'DevFlow', link: '/devflow/' },
        { text: 'How-to guides', items: pages('devflow', 'add-to-your-app', 'opendevelop') },
        { text: 'Reference', items: pages('devflow', 'http-api') }
      ],
      '/history/': [
        { text: 'History', link: '/history/', items: pages('history', 'sharpdevelop', 'opendevelop') }
      ]
    },
    outline: { level: [2, 3] },
    search: {
      provider: 'local',
      options: {
        locales: {
          'zh-hans': searchTexts('搜索', '清除搜索条件', '没有找到相关结果：', ['选择', '切换', '关闭'], '显示详细列表', '返回'),
          'zh-hant': searchTexts('搜尋', '清除搜尋條件', '找不到相關結果：', ['選取', '切換', '關閉'], '顯示詳細清單', '返回')
        }
      }
    },
    editLink: { pattern: `${repository}/edit/master/:path`, text: 'Edit this page on GitHub' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lextudio/OpenDevelop' }],
    footer: { message: 'OpenDevelop: <a href="https://github.com/lextudio/OpenDevelop/blob/master/LICENSE">License</a> and <a href="https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md">third-party notices</a>. <a href="/privacy">Privacy</a>', copyright: 'Copyright © 2026 <a href="https://lextudio.com">LeXtudio Inc.</a>' }
  }
})
