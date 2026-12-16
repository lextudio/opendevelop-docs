import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { dirname, posix, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const repository = 'https://github.com/lextudio/opendevelop-docs'
const site = 'https://opendevelop.net'

// Pages that GitHub shows but the site does not. README.md is the entry page on GitHub; index.md is the one of the site.
const excluded = ['README.md', 'CONTRIBUTING.md']

/** Sidebar entries for the pages of a folder, in the given order. The text is the heading of the page. */
function pages(folder: string, ...names: string[]): DefaultTheme.SidebarItem[] {
  return names.map(name => ({
    text: /^# (.+)$/m.exec(readFileSync(resolve(root, folder, `${name}.md`), 'utf8'))![1],
    link: `/${folder}/${name}`
  }))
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

export default defineConfig({
  title: 'OpenDevelop',
  description: 'Documentation for OpenDevelop, an open-source IDE for C# and .NET',
  lang: 'en-US',
  cleanUrls: true,
  head: [['link', { rel: 'icon', type: 'image/png', href: '/logo.png' }]],
  sitemap: { hostname: site },
  // www.opendevelop.net serves the same pages; this names the address that search engines should show.
  transformHead({ pageData }) {
    if (pageData.isNotFound) return []
    const path = pageData.relativePath.replace(/(^|\/)index\.md$/, '$1').replace(/\.md$/, '')
    return [['link', { rel: 'canonical', href: `${site}/${path}` }]]
  },
  srcExclude: [...excluded, 'artifacts/**', 'tmp/**', 'extensibility/samples/**', 'ui-framework/samples/**', 'tools/**'],
  rewrites: id => id.replace(/README\.md$/, 'index.md'),
  markdown: {
    // The same anchors as on GitHub, so that links between the pages work in both places.
    anchor: { slugify: text => text.trim().toLowerCase().replace(/[^\p{L}\p{N}\p{M}_\- ]/gu, '').replace(/ /g, '-') },
    config(md) {
      md.core.ruler.push('site-links', state => {
        const page = posix.relative(root, state.env.realPath ?? state.env.path)
        for (const token of state.tokens.flatMap(block => block.children ?? []))
          if (token.type === 'link_open') token.attrSet('href', siteLink(token.attrGet('href')!, page))
      })
    }
  },
  themeConfig: {
    logo: '/logo.png',
    nav: [
      { text: 'Manual', link: '/manual/', activeMatch: '^/manual/' },
      { text: 'Extensibility', link: '/extensibility/', activeMatch: '^/extensibility/(?!reference)' },
      { text: 'API reference', link: '/extensibility/reference/', activeMatch: '^/extensibility/reference/' },
      { text: 'UI framework', link: '/ui-framework/', activeMatch: '^/ui-framework/' },
      { text: 'DevFlow', link: '/devflow/', activeMatch: '^/devflow/' },
      { text: 'History', link: '/history/', activeMatch: '^/history/' },
      { text: 'Download', link: 'https://github.com/lextudio/OpenDevelop/releases' }
    ],
    // Each part is arranged by the Diataxis types (tutorials, how-to guides, reference, explanation); see CONTRIBUTING.md.
    // Only the sidebar groups pages by type: the files, and so the URLs, stay where they are.
    sidebar: {
      '/manual/': [
        { text: 'User manual', link: '/manual/' },
        { text: 'Tutorials', items: pages('manual', 'first-project', 'several-projects') },
        {
          text: 'How-to guides',
          items: [
            { text: 'Set up', collapsed: false, items: pages('manual', 'installation', 'appearance', 'windows', 'addins', 'extra-addins', 'html-intellisense', 'dockerfile') },
            { text: 'Write code', collapsed: false, items: pages('manual', 'projects', 'editor', 'bookmarks', 'search', 'packages', 'text-templates', 'designers', 'vb-fsharp-desktop') },
            { text: 'Build, run and test', collapsed: false, items: pages('manual', 'building', 'problems', 'debugging', 'unit-testing', 'web-projects', 'android', 'android-apps', 'ios-apps', 'assemblies') },
            { text: 'Other tools', collapsed: false, items: pages('manual', 'git', 'terminal', 'google-cloud', 'azure-functions', 'aws-lambda', 'aspire') },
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
    search: { provider: 'local' },
    editLink: { pattern: `${repository}/edit/master/:path`, text: 'Edit this page on GitHub' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lextudio/OpenDevelop' }],
    footer: { message: 'OpenDevelop: <a href="https://github.com/lextudio/OpenDevelop/blob/master/LICENSE">License</a> and <a href="https://github.com/lextudio/OpenDevelop/blob/master/THIRD-PARTY-NOTICES.md">third-party notices</a>. <a href="/privacy">Privacy</a>', copyright: 'Copyright © 2026 <a href="https://lextudio.com">LeXtudio Inc.</a>' }
  }
})
