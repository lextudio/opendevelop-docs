import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs'
import { dirname, posix, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const repository = 'https://github.com/lextudio/opendevelop-docs'
const site = 'https://opendevelop.net'
const tagManager = 'GTM-PLJKKWDF'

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
  head: [
    ['link', { rel: 'icon', type: 'image/png', href: '/logo.png' }],
    // Google Tag Manager. The condition keeps local and preview copies of the site out of the statistics.
    ['script', {}, `if (/(^|\\.)opendevelop\\.net$/.test(location.hostname))
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});
var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;
j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','${tagManager}');`]
  ],
  // The part of Google Tag Manager for browsers without JavaScript. It belongs at the start of the body.
  transformHtml: html => html.replace(/<body[^>]*>/, body => `${body}<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=${tagManager}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>`),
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
      { text: 'History', link: '/history/', activeMatch: '^/history/' },
      { text: 'Download', link: 'https://github.com/lextudio/OpenDevelop/releases' }
    ],
    sidebar: {
      '/manual/': [
        { text: 'User manual', link: '/manual/', items: pages('manual', 'installation', 'first-project') },
        { text: 'Everyday work', items: pages('manual', 'editor', 'building', 'debugging') },
        { text: 'Setting up the IDE', items: pages('manual', 'appearance', 'html-intellisense') }
      ],
      '/extensibility/': [
        {
          text: 'Extensibility', link: '/extensibility/',
          items: pages('extensibility', 'getting-started', 'concepts', 'commands', 'editor', 'tool-windows', 'settings',
            'publishing', 'from-addin-tree', 'from-visual-studio')
        },
        { text: 'API reference', link: '/extensibility/reference/', collapsed: true, items: reference() }
      ],
      '/ui-framework/': [
        {
          text: 'UI framework', link: '/ui-framework/',
          items: pages('ui-framework', 'first-program', 'migrating', 'openavalon')
        }
      ],
      '/history/': [
        { text: 'History', link: '/history/', items: pages('history', 'sharpdevelop', 'opendevelop') }
      ]
    },
    outline: { level: [2, 3] },
    search: { provider: 'local' },
    editLink: { pattern: `${repository}/edit/master/:path`, text: 'Edit this page on GitHub' },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lextudio/OpenDevelop' }],
    footer: { message: 'Released under the MIT License.', copyright: 'Copyright © 2026 LeXtudio Inc.' }
  }
})
