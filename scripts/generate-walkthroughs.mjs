// Writes the walkthroughs of the IDE as pages of the manual, in the three languages of the site.
//   node scripts/generate-walkthroughs.mjs [--check] [OpenDevelop checkout, default ../OpenDevelop] [commit or tag, default HEAD]
//
// The IDE is the only place where these texts are written and translated: the steps are in its C# code, the English texts in its
// resources, the translations in translations/xliff. This script reads the committed files, so changes in the working tree do not count.
//   manual/walkthroughs/*.md   one page for each walkthrough, and _list.md, which manual/walkthroughs.md includes
//   the articles               one line between two comments, with the walkthroughs that belong to the article
// walkthroughs.json says which articles belong to a walkthrough; the first one, and all without an anchor, get the line.
// With --check nothing is written: the exit code is 1 when a file is out of date.
import { execFileSync } from 'node:child_process'
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { dirname, posix, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const args = process.argv.slice(2).filter(arg => arg !== '--check')
const check = process.argv.includes('--check')
const checkout = resolve(args[0] ?? resolve(root, '../OpenDevelop'))
const commit = args[1] ?? 'HEAD'
const articles = JSON.parse(readFileSync(resolve(root, 'scripts/walkthroughs.json'), 'utf8'))

const languages = [
  {
    folder: '', xliff: undefined,
    generated: 'Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE.',
    intro: (help, menu, title) => `This is the walkthrough **${title}** of the IDE. There, **${help} > ${menu}** shows the same steps and ticks what you have done.`,
    desktop: 'It is not in the web version.', button: 'Button in the IDE:', more: 'Read more', separator: ', ', stop: '.', colon: ': ',
    article: 'To follow the steps in the IDE, use a walkthrough', name: 'Walkthrough', content: 'What you do'
  },
  {
    folder: 'zh-hans/', xliff: 'zh-Hans',
    generated: '由 scripts/generate-walkthroughs.mjs 从 OpenDevelop 生成。请勿编辑，请在 IDE 中修改文本。',
    intro: (help, menu, title) => `这是 IDE 中的学习导览**${title}**。在 IDE 中选择**${help} > ${menu}**，可以看到同样的步骤，并标出已经完成的部分。`,
    desktop: '网页版中没有这个导览。', button: 'IDE 中的按钮：', more: '更多内容', separator: '、', stop: '。', colon: '：',
    article: '想在 IDE 中跟着步骤操作，可以使用学习导览', name: '学习导览', content: '做什么'
  },
  {
    folder: 'zh-hant/', xliff: 'zh-Hant',
    generated: '由 scripts/generate-walkthroughs.mjs 從 OpenDevelop 產生。請勿編輯，請在 IDE 中修改文字。',
    intro: (help, menu, title) => `這是 IDE 中的學習導覽**${title}**。在 IDE 中選擇**${help} > ${menu}**，可以看到同樣的步驟，並標出已經完成的部分。`,
    desktop: '網頁版中沒有這個導覽。', button: 'IDE 中的按鈕：', more: '更多內容', separator: '、', stop: '。', colon: '：',
    article: '想在 IDE 中跟著步驟操作，可以使用學習導覽', name: '學習導覽', content: '做什麼'
  }
]

const git = (...command) => execFileSync('git', ['-C', checkout, ...command], { encoding: 'utf8', maxBuffer: 1 << 28 })
const show = path => git('show', `${commit}:${path}`).replace(/^\ufeff/, '').replace(/\r\n/g, '\n')
const unescape = text => text.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'")
  .replace(/&#x([0-9a-f]+);/gi, (_, code) => String.fromCodePoint(parseInt(code, 16))).replace(/&#(\d+);/g, (_, code) => String.fromCodePoint(+code)).replace(/&amp;/g, '&')

// ---- The texts

const files = git('ls-tree', '-r', '--name-only', commit).split('\n')
const english = new Map()
for (const [, key, value] of show('data/resources/StringResources.resx').matchAll(/<data name="([^"]+)"[^>]*>\s*<value>([\s\S]*?)<\/value>/g))
  english.set(key, unescape(value))
for (const file of files.filter(file => /^src\/.*\/\.vsextension\/string-resources\.json$/.test(file)))
  for (const [key, value] of Object.entries(JSON.parse(show(file)))) if (!english.has(key)) english.set(key, value)

function translations(name) {
  const texts = new Map()
  for (const [, key, unit] of show(`translations/xliff/${name}.xlf`).matchAll(/<unit [^>]*?name="([^"]+)"[^>]*>([\s\S]*?)<\/unit>/g)) {
    const part = tag => unit.match(new RegExp(`<${tag}(?: [^>]*)?>([\\s\\S]*?)</${tag}>`))?.[1]
    const [source, target] = [part('source'), part('target')].map(text => text === undefined ? text : unescape(text.replace(/<[^>]+>/g, '')))
    if (!texts.has(key)) texts.set(key, { source, target })
  }
  return key => {
    const text = texts.get(key)
    if (!text?.target) throw new Error(`${name} has no translation of ${key}`)
    if (text.source !== english.get(key)) throw new Error(`The ${name} translation of ${key} belongs to another English text`)
    return text.target
  }
}

// ---- The walkthroughs

const literal = String.raw`"((?:[^"\\]|\\.)*)"`
const walkthroughs = []
for (const file of files.filter(file => /^src\/.*Walkthroughs?\.cs$/.test(file))) {
  const code = show(file).replace(/^\s*\/\/.*$/gm, '')
  const actions = new Map([...code.matchAll(new RegExp(String.raw`WalkthroughAction (\w+) => WalkthroughAction\.Command<\w+>\(${literal}\)`, 'g'))].map(match => [match[1], match[2]]))
  const starts = [...code.matchAll(/public static Walkthrough \w+/g)].map(match => match.index)
  starts.forEach((start, index) => {
    const body = code.slice(start, starts[index + 1])
    const [, id, title, description] = body.match(new RegExp(String.raw`new\(${literal}, ${literal}, ${literal}`)) ?? []
    if (!id) throw new Error(`Cannot read a walkthrough in ${file}`)
    const steps = body.split('new WalkthroughStep(').slice(1).map(step => {
      const [, name, heading, text] = step.match(new RegExp(String.raw`^${literal}, ${literal}, ${literal}`)) ?? []
      if (!name) throw new Error(`Cannot read a step of ${id}`)
      const action = step.match(/\bAction = (.+),/)?.[1]
      if (!action) return { name, heading, text }
      const command = action.match(new RegExp(String.raw`^WalkthroughAction\.(?:Command<\w+>\(|Open\()${literal}(?:, ${literal})?\)$`))
      if (!command && !actions.has(action)) throw new Error(`Cannot read the button ${action} of ${id}`)
      return { name, heading, text, button: command ? command[1] : actions.get(action), address: command?.[2] }
    })
    const order = +(body.match(/\bOrder = (\d+)/)?.[1] ?? 0)
    walkthroughs.push({ id, title, description, steps, order, desktop: /VisibleWhen = !ActivationConstraint\.ClientContext\([^)]*IsBrowser/.test(body) })
    if (/VisibleWhen = (?!!ActivationConstraint\.ClientContext\([^)]*IsBrowser)/.test(body)) throw new Error(`Cannot read when ${id} is visible`)
  })
}
if (walkthroughs.length === 0) throw new Error(`No walkthroughs in ${checkout}`)
walkthroughs.sort((a, b) => a.order - b.order)
for (const { id } of walkthroughs) if (!articles[id]) throw new Error(`scripts/walkthroughs.json has no articles for ${id}`)
for (const id of Object.keys(articles)) if (!walkthroughs.some(walkthrough => walkthrough.id === id)) throw new Error(`The IDE has no walkthrough ${id}`)

// ---- The pages

const outputs = new Map()
const escape = text => text.replace(/[\\`*_[\]<|{}]/g, '\\$&').replace(/^(#|>|[-+] |\d+\. )/, '\\$1')
const label = text => escape(text.replace(/\((?:&)\w\)/, '').replace(/&/g, '').replace(/(\.\.\.|…)$/, ''))
const keys = /\$\{res:([^}]+)\}|%([\w.]+)%/g

/** The kind of code in the fence. */
const kind = lines => lines.some(line => /^(npm|dotnet|git|codex|claude|opencode) /.test(line)) ? 'bash' : lines.every(line => /^\s*"/.test(line)) ? 'json'
  : lines.some(line => /[;{]$|^#:/.test(line)) ? 'csharp' : 'text'

for (const language of languages) {
  const translate = language.xliff ? translations(language.xliff) : key => {
    if (!english.has(key)) throw new Error(`No text ${key}`)
    return english.get(key)
  }
  // The key can have another kind of text around it, such as "\n\n" between two.
  const fill = (text, resolveKey) => text.replace(/\\n/g, '\n').replace(keys, (_, resource, percent) => resolveKey(resource ?? percent))
  const localize = text => fill(text, translate)
  const [help, menu] = [label(translate('XML.MainMenu.HelpMenu')), label(translate('Walkthrough.Title'))]

  /** A line that is the same in all languages, apart from the texts in its strings, is code. */
  const untranslated = text => {
    const skeleton = line => line.replace(/"[^"]*"/g, '""')
    const own = [''].concat(languages.filter(other => other.xliff).map(other => other.xliff))
    const versions = own.map(name => new Set(fill(text, name ? key => cached(name)(key) : key => english.get(key)).split('\n').map(skeleton)))
    return line => versions.every(version => version.has(skeleton(line))) && !/[:：]$/.test(line)
  }

  const markdown = text => {
    const isCode = untranslated(text)
    const blocks = []
    for (const paragraph of localize(text).split(/\n{2,}/)) {
      paragraph.split('\n').forEach((line, index) => {
        const last = blocks.at(-1), code = isCode(line)
        if (last && last.code === code && (index > 0 || code)) last.lines.push(...(index === 0 ? [''] : []), line)
        else blocks.push({ code, lines: [line] })
      })
    }
    return blocks.map(({ code, lines }) => code ? ['```' + kind(lines), ...lines, '```'].join('\n') : lines.map(escape).join('  \n')).join('\n\n')
  }

  const heading = path => {
    const file = resolve(root, language.folder, path)
    return existsSync(file) ? /^# (.+?)(?: \{#[^}]*\})?$/m.exec(readFileSync(file, 'utf8'))[1] : undefined
  }
  const list = [`| ${language.name} | ${language.content} |`, '|---|---|']
  const lines = new Map()

  for (const walkthrough of walkthroughs) {
    const title = escape(localize(walkthrough.title))
    const link = path => posix.relative('manual/walkthroughs', path)
    const page = [`<!-- ${language.generated} -->`, `# ${title}`, escape(localize(walkthrough.description)),
      language.intro(help, menu, title) + (walkthrough.desktop ? (language.xliff ? '' : ' ') + language.desktop : '')]
    walkthrough.steps.forEach((step, index) => {
      page.push(`## ${index + 1}. ${escape(localize(step.heading))} {#${step.name}}`, markdown(step.text))
      if (step.address) {
        // An address of this site leads to the same language.
        const own = step.address.match(/^https:\/\/opendevelop\.net\/(.+)$/)?.[1]
        page.push(`[${label(localize(step.button))}](${own ? link(`${own}.md`) : step.address})`)
      } else if (step.button) page.push(`${language.button}${language.xliff ? '' : ' '}**${label(localize(step.button))}**`)
    })
    const related = articles[walkthrough.id].filter(path => heading(path.split('#')[0]))
    // Not the page that a step has a link to already.
    const more = related.filter(path => !page.some(part => part.endsWith(`](${link(path)})`)))
    if (more.length > 0) page.push(`## ${language.more} {#read-more}`, more.map(path => `- [${heading(path.split('#')[0])}](${link(path)})`).join('\n'))
    if (related.length === 0) console.warn(`${language.folder}${walkthrough.id}: no article exists yet (${articles[walkthrough.id].join(', ')})`)
    outputs.set(`${language.folder}manual/walkthroughs/${walkthrough.id}.md`, page.join('\n\n') + '\n')
    list.push(`| [${title}](walkthroughs/${walkthrough.id}.md) | ${escape(localize(walkthrough.description))} |`)
    for (const path of related.filter(path => !path.includes('#'))) {
      const target = posix.relative(posix.dirname(path), `manual/walkthroughs/${walkthrough.id}.md`)
      lines.set(path, [...lines.get(path) ?? [], `[${title}](${target})`])
    }
  }
  outputs.set(`${language.folder}manual/walkthroughs/_list.md`, list.join('\n') + '\n')

  for (const [path, links] of lines) {
    const name = language.folder + path
    const text = readFileSync(resolve(root, name), 'utf8')
    const [begin, end] = ['<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->', '<!-- /walkthroughs -->']
    const block = `${begin}\n${language.article}${language.colon}${links.join(language.separator)}${language.stop}\n${end}`
    const at = text.indexOf(begin)
    outputs.set(name, at >= 0
      ? text.slice(0, at) + block + text.slice(text.indexOf(end, at) + end.length)
      : text.replace(/^## /m, () => `${block}\n\n## `))
  }
}

function cached(name) {
  cached.all ??= new Map()
  if (!cached.all.has(name)) cached.all.set(name, translations(name))
  return cached.all.get(name)
}

// ---- Write or compare

const outdated = [...outputs].filter(([name, text]) => !existsSync(resolve(root, name)) || readFileSync(resolve(root, name), 'utf8') !== text).map(([name]) => name)
const removed = languages.map(language => `${language.folder}manual/walkthroughs`).filter(folder => existsSync(resolve(root, folder)))
  .flatMap(folder => readdirSync(resolve(root, folder)).map(name => `${folder}/${name}`)).filter(name => !outputs.has(name))
if (check) {
  for (const name of [...outdated, ...removed]) console.error(`Out of date: ${name}`)
  process.exitCode = outdated.length + removed.length > 0 ? 1 : 0
} else {
  for (const name of outdated) {
    mkdirSync(dirname(resolve(root, name)), { recursive: true })
    writeFileSync(resolve(root, name), outputs.get(name))
  }
  for (const name of removed) rmSync(resolve(root, name))
}
console.log(`${walkthroughs.length} walkthroughs of OpenDevelop ${git('rev-parse', '--short', commit).trim()}: ${outdated.length} files ${check ? 'out of date' : 'written'}, ${removed.length} ${check ? 'too many' : 'removed'}.`)
