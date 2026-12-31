// Writes the walkthroughs of the IDE as pages of the manual, in every language of the site: those whose folder has an index.md.
//   node scripts/generate-walkthroughs.mjs [--check] [OpenDevelop checkout, default ../OpenDevelop] [commit or tag, default HEAD]
//
// The IDE is the only place where these texts are written and translated: the steps are in its C# code, the English texts in its
// resources, the translations in translations/xliff. This script reads the committed files, so changes in the working tree do not count.
//   manual/walkthroughs/*.md   one page for each walkthrough, and _list.md, which manual/walkthroughs.md includes
//   the articles               one line between two comments, with the walkthroughs that belong to the article
// The list has the groups of the pad in the IDE, in the same order.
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
    folder: '', xliff: undefined, space: ' ',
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
  },
  {
    folder: 'ja/', xliff: 'ja',
    generated: 'scripts/generate-walkthroughs.mjs が OpenDevelop から生成します。編集せず、IDE のテキストを変更してください。',
    intro: (help, menu, title) => `これは IDE のチュートリアル**${title}**です。IDE で**${help} > ${menu}**を選択すると、同じ手順が表示され、終えたものに印が付きます。`,
    desktop: 'Web 版にはこのチュートリアルはありません。', button: 'IDE のボタン: ', more: '関連項目', separator: '、', stop: '。', colon: ': ',
    article: 'IDE の中で手順に沿って進めるには、チュートリアルを使います', name: 'チュートリアル', content: '内容'
  },
  {
    folder: 'ko/', xliff: 'ko', space: ' ',
    generated: 'scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요.',
    intro: (help, menu, title) => `IDE의 따라 하기 **${title}** 내용입니다. IDE에서 **${help} > ${menu}**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다.`,
    desktop: '웹 버전에는 없습니다.', button: 'IDE의 단추:', more: '더 읽을거리', separator: ', ', stop: '.', colon: ': ',
    article: 'IDE에서 단계를 따라가려면 따라 하기를 사용하세요', name: '따라 하기', content: '내용'
  },
  {
    folder: 'de/', xliff: 'de', space: ' ',
    generated: 'Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE.',
    intro: (help, menu, title) => `Dies ist die Einführung **${title}** der IDE. Dort zeigt **${help} > ${menu}** dieselben Schritte und hakt ab, was Sie erledigt haben.`,
    desktop: 'In der Webversion gibt es sie nicht.', button: 'Schaltfläche in der IDE:', more: 'Mehr dazu', separator: ', ', stop: '.', colon: ': ',
    article: 'Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung', name: 'Einführung', content: 'Was Sie tun'
  },
  {
    folder: 'fr/', xliff: 'fr', space: ' ',
    generated: "Généré à partir d'OpenDevelop par scripts/generate-walkthroughs.mjs. Ne pas modifier : changez le texte dans l'IDE.",
    intro: (help, menu, title) => `Ceci est la visite guidée **${title}** de l'IDE. Dans l'IDE, **${help} > ${menu}** montre les mêmes étapes et coche ce que vous avez fait.`,
    desktop: "Elle n'existe pas dans la version web.", button: "Bouton dans l'IDE\u00a0:", more: 'En savoir plus', separator: ', ', stop: '.', colon: '\u00a0: ',
    article: "Pour suivre les étapes dans l'IDE, utilisez une visite guidée", name: 'Visite guidée', content: 'Ce que vous faites'
  },
  {
    folder: 'es/', xliff: 'es', space: ' ',
    generated: 'Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE.',
    intro: (help, menu, title) => `Esta es la guía paso a paso **${title}** del IDE. En él, **${help} > ${menu}** muestra los mismos pasos y marca lo que ya ha hecho.`,
    desktop: 'No está en la versión web.', button: 'Botón en el IDE:', more: 'Más información', separator: ', ', stop: '.', colon: ': ',
    article: 'Para seguir los pasos en el IDE, use una guía paso a paso', name: 'Guía', content: 'Lo que hará'
  },
  {
    folder: 'pt-br/', xliff: 'pt-br', space: ' ',
    generated: 'Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE.',
    intro: (help, menu, title) => `Este é o guia passo a passo **${title}** do IDE. Nele, **${help} > ${menu}** mostra as mesmas etapas e marca o que você já fez.`,
    desktop: 'Ele não está na versão Web.', button: 'Botão no IDE:', more: 'Saiba mais', separator: ', ', stop: '.', colon: ': ',
    article: 'Para seguir as etapas no IDE, use um guia passo a passo', name: 'Guia', content: 'O que você faz'
  },
  {
    folder: 'ru/', xliff: 'ru', space: ' ',
    generated: 'Создано из OpenDevelop скриптом scripts/generate-walkthroughs.mjs. Не редактируйте: измените текст в IDE.',
    intro: (help, menu, title) => `Это пошаговое руководство **${title}** из IDE. Там **${help} > ${menu}** показывает те же шаги и отмечает то, что вы уже сделали.`,
    desktop: 'В веб-версии его нет.', button: 'Кнопка в IDE:', more: 'Дополнительные сведения', separator: ', ', stop: '.', colon: ': ',
    article: 'Чтобы выполнять шаги в самой IDE, используйте пошаговое руководство', name: 'Руководство', content: 'Что вы делаете'
  },
  {
    folder: 'it/', xliff: 'it', space: ' ',
    generated: 'Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE.',
    intro: (help, menu, title) => `Questa è la guida passo passo **${title}** dell’IDE. Lì **${help} > ${menu}** mostra gli stessi passaggi e segna quelli che hai già completato.`,
    desktop: 'Non è disponibile nella versione web.', button: 'Pulsante nell’IDE:', more: 'Altre informazioni', separator: ', ', stop: '.', colon: ': ',
    article: 'Per seguire i passaggi nell’IDE, usa una guida passo passo', name: 'Guida', content: 'Che cosa fai'
  },
  {
    folder: 'pt/', xliff: 'pt', space: ' ',
    generated: 'Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE.',
    intro: (help, menu, title) => `Este é o guia passo a passo **${title}** do IDE. Aí, **${help} > ${menu}** mostra os mesmos passos e assinala os que já concluiu.`,
    desktop: 'Não está disponível na versão Web.', button: 'Botão no IDE:', more: 'Saber mais', separator: ', ', stop: '.', colon: ': ',
    article: 'Para seguir os passos no IDE, utilize um guia passo a passo', name: 'Guia', content: 'O que vai fazer'
  },
  {
    folder: 'es-mx/', xliff: 'es-mx', space: ' ',
    generated: 'Generado a partir de OpenDevelop por scripts/generate-walkthroughs.mjs. No lo edite: cambie el texto en el IDE.',
    intro: (help, menu, title) => `Esta es la guía paso a paso **${title}** del IDE. En él, **${help} > ${menu}** muestra los mismos pasos y marca lo que ya hizo.`,
    desktop: 'No está en la versión web.', button: 'Botón en el IDE:', more: 'Más información', separator: ', ', stop: '.', colon: ': ',
    article: 'Para seguir los pasos en el IDE, use una guía paso a paso', name: 'Guía', content: 'Lo que hará'
  },
  {
    folder: 'nl/', xliff: 'nl', space: ' ',
    generated: 'Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE.',
    intro: (help, menu, title) => `Dit is de rondleiding **${title}** van de IDE. Daar toont **${help} > ${menu}** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.`,
    desktop: 'In de webversie is deze er niet.', button: 'Knop in de IDE:', more: 'Meer lezen', separator: ', ', stop: '.', colon: ': ',
    article: 'Gebruik een rondleiding om de stappen in de IDE te volgen', name: 'Rondleiding', content: 'Wat u doet'
  },
  {
    folder: 'sv/', xliff: 'sv', space: ' ',
    generated: 'Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n.',
    intro: (help, menu, title) => `Det här är genomgången **${title}** i IDE:n. Där visar **${help} > ${menu}** samma steg och bockar av det du har gjort.`,
    desktop: 'Den finns inte i webbversionen.', button: 'Knapp i IDE:n:', more: 'Läs mer', separator: ', ', stop: '.', colon: ': ',
    article: 'Använd en genomgång för att följa stegen i IDE:n', name: 'Genomgång', content: 'Vad du gör'
  },
  {
    folder: 'no/', xliff: 'no', space: ' ',
    generated: 'Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en.',
    intro: (help, menu, title) => `Dette er gjennomgangen **${title}** i IDE-en. Der viser **${help} > ${menu}** de samme trinnene og krysser av det du har gjort.`,
    desktop: 'Den finnes ikke i nettversjonen.', button: 'Knapp i IDE-en:', more: 'Les mer', separator: ', ', stop: '.', colon: ': ',
    article: 'Bruk en gjennomgang for å følge trinnene i IDE-en', name: 'Gjennomgang', content: 'Hva du gjør'
  },
  {
    folder: 'fi/', xliff: 'fi', space: ' ',
    generated: 'Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä.',
    intro: (help, menu, title) => `Tämä on IDE:n opastus **${title}**. IDE:ssä **${help} > ${menu}** näyttää samat vaiheet ja merkitsee tehdyt.`,
    desktop: 'Sitä ei ole verkkoversiossa.', button: 'Painike IDE:ssä:', more: 'Lue lisää', separator: ', ', stop: '.', colon: ': ',
    article: 'Jos haluat seurata vaiheita IDE:ssä, käytä opastusta', name: 'Opastus', content: 'Mitä teet'
  },
  {
    folder: 'pl/', xliff: 'pl', space: ' ',
    generated: 'Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE.',
    intro: (help, menu, title) => `To jest przewodnik **${title}** ze środowiska IDE. Tam **${help} > ${menu}** pokazuje te same kroki i zaznacza te, które już wykonano.`,
    desktop: 'Nie ma go w wersji internetowej.', button: 'Przycisk w środowisku IDE:', more: 'Więcej informacji', separator: ', ', stop: '.', colon: ': ',
    article: 'Aby wykonywać kroki w środowisku IDE, użyj przewodnika', name: 'Przewodnik', content: 'Co zrobisz'
  },
  {
    folder: 'cs/', xliff: 'cs', space: ' ',
    generated: 'Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE.',
    intro: (help, menu, title) => `Toto je průvodce **${title}** z IDE. Tam **${help} > ${menu}** zobrazí stejné kroky a označí, co jste už udělali.`,
    desktop: 'Ve webové verzi není.', button: 'Tlačítko v IDE:', more: 'Další informace', separator: ', ', stop: '.', colon: ': ',
    article: 'Chcete-li kroky provádět přímo v IDE, použijte průvodce', name: 'Průvodce', content: 'Co uděláte'
  },
  {
    folder: 'hu/', xliff: 'hu', space: ' ',
    generated: 'Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa.',
    intro: (help, menu, title) => `Ez az IDE **${title}** című útmutatója. Az IDE-ben a **${help} > ${menu}** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett.`,
    desktop: 'A webes verzióban nem érhető el.', button: 'Gomb az IDE-ben:', more: 'További információ', separator: ', ', stop: '.', colon: ': ',
    article: 'Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót', name: 'Útmutató', content: 'Mit fog csinálni'
  },
  {
    folder: 'ro/', xliff: 'ro', space: ' ',
    generated: 'Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE.',
    intro: (help, menu, title) => `Acesta este ghidul pas cu pas **${title}** din IDE. Acolo, **${help} > ${menu}** afișează aceiași pași și îi bifează pe cei făcuți.`,
    desktop: 'Nu există în versiunea web.', button: 'Buton în IDE:', more: 'Mai multe informații', separator: ', ', stop: '.', colon: ': ',
    article: 'Pentru a urma pașii în IDE, folosiți un ghid pas cu pas', name: 'Ghid', content: 'Ce faceți'
  },
  {
    folder: 'tr/', xliff: 'tr', space: ' ',
    generated: 'scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin.',
    intro: (help, menu, title) => `Bu, IDE’deki **${title}** adım adım kılavuzudur. IDE’de **${help} > ${menu}** aynı adımları gösterir ve yaptıklarınızı işaretler.`,
    desktop: 'Web sürümünde yoktur.', button: 'IDE’deki düğme:', more: 'Daha fazla bilgi', separator: ', ', stop: '.', colon: ': ',
    article: 'Adımları IDE’de izlemek için adım adım kılavuz kullanın', name: 'Kılavuz', content: 'Ne yapacaksınız'
  }
]
// The site has a language as soon as it has its first page.
const written = languages.filter(({ folder }) => existsSync(resolve(root, folder, 'index.md')))
// ${Key:Build} in a text is the key of a command. The pages name the key of the default scheme, Visual Studio (KeyBindingSchemes.cs
// of the IDE; the names are in ShortcutTagProvider.cs). StartWithoutDebugging is left out on purpose: its key differs on macOS.
const shortcuts = {
  Build: 'Ctrl+Shift+B', Breakpoint: 'F9', Start: 'F5', Continue: 'F5', Stop: 'Shift+F5', StepOver: 'F10', StepInto: 'F11', GoTo: 'Ctrl+G',
  GoToDefinition: 'F12', FindReferences: 'Shift+F12', Rename: 'Ctrl+R, Ctrl+R', Format: 'Ctrl+K, Ctrl+D', QuickWatch: 'Shift+F9',
  StepOut: 'Shift+F11', SendToCSharpInteractive: 'Alt+Enter'
}
// The pages of these languages call some keys by the names on their keyboards, as their other articles do.
const keyNames = {
  de: { Ctrl: 'Strg', Shift: 'Umschalt' }, fr: { Shift: 'Maj' }, es: { Shift: 'Mayús' }, 'es-mx': { Shift: 'Mayús' },
  it: { Shift: 'Maiusc' }, fi: { Shift: 'Vaihto' }, sv: { Shift: 'Skift' }
}
const shortcut = (name, language) => {
  if (!Object.hasOwn(shortcuts, name)) throw new Error(`No key for \${Key:${name}} in scripts/generate-walkthroughs.mjs`)
  return shortcuts[name].replace(/Ctrl|Shift/g, key => keyNames[language]?.[key] ?? key)
}

const git = (...command) => execFileSync('git', ['-C', checkout, ...command], { encoding: 'utf8', maxBuffer: 1 << 28 })
const show = path => git('show', `${commit}:${path}`).replace(/^\ufeff/, '').replace(/\r\n/g, '\n')
const unescape = text => text.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'")
  .replace(/&#x([0-9a-f]+);/gi, (_, code) => String.fromCodePoint(parseInt(code, 16))).replace(/&#(\d+);/g, (_, code) => String.fromCodePoint(+code)).replace(/&amp;/g, '&')

// ---- The texts

const files = git('ls-tree', '-r', '--name-only', commit).split('\n')
const english = new Map()
for (const [, key, value] of show('data/resources/StringResources.resx').matchAll(/<data name="([^"]+)"[^>]*>\s*<value>([\s\S]*?)<\/value>/g))
  english.set(key, unescape(value))
// The IDE writes the version of its own OpenAvalon at this place.
const openAvalon = JSON.parse(show('global.json').replace(/^\s*\/\/.*$/gm, ''))['msbuild-sdks']['OpenAvalon.Sdk']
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
const groups = [...show('src/Main/Extensibility/OpenDevelop.Extensibility/Walkthroughs.cs').matchAll(/public static WalkthroughGroup (\w+) \{ get; \} = new\("([^"]+)"/g)]
  .map(([, name, title]) => ({ name, title }))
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
    const group = groups.findIndex(({ name }) => name === body.match(/\bGroup = WalkthroughGroup\.(\w+)/)?.[1])
    if (group < 0) throw new Error(`${id} has no group`)
    walkthroughs.push({ id, title, description, steps, order, group, desktop: /VisibleWhen = !ActivationConstraint\.ClientContext\([^)]*IsBrowser/.test(body) })
    if (/VisibleWhen = (?!!ActivationConstraint\.ClientContext\([^)]*IsBrowser)/.test(body)) throw new Error(`Cannot read when ${id} is visible`)
  })
}
if (walkthroughs.length === 0) throw new Error(`No walkthroughs in ${checkout}`)
walkthroughs.sort((a, b) => a.group - b.group || a.order - b.order)
for (const { id } of walkthroughs) if (!articles[id]) throw new Error(`scripts/walkthroughs.json has no articles for ${id}`)
for (const id of Object.keys(articles)) if (!walkthroughs.some(walkthrough => walkthrough.id === id)) throw new Error(`The IDE has no walkthrough ${id}`)

// ---- The pages

const outputs = new Map()
// An address in a sentence is an example, not a link.
const escape = text => text.replace(/[\\`*_[\]<|{}]/g, '\\$&').replace(/^(#|>|[-+] |\d+\. )/, '\\$1')
  .replace(/\bhttps?:\/\/[\w.:/-]*\w/g, '`$&`')
const label = text => escape(text.replace(/\((?:&)\w\)/, '').replace(/&/g, '').replace(/(\.\.\.|…)$/, ''))
const keys = /\$\{res:([^}]+)\}|%([\w.]+)%/g

/** The kind of code in the fence. "C#:" or "Visual Basic:" can stand above it, and some walkthroughs are about one language. */
const languageOf = { 'learn-fsharp': 'fsharp', 'learn-visual-basic': 'vb', 'first-node-program': 'typescript' }
const kind = (lines, above, id) => {
  const first = lines.find(line => line.trim())
  return above === 'C#:' ? 'csharp' : above === 'Visual Basic:' ? 'vb'
    : lines.some(line => /^(npm|dotnet|git|gh|codex|claude|opencode) /.test(line)) ? 'bash'
    : /^\s*</.test(first) && !first.startsWith('<#') ? 'xml'
    : first.startsWith('@page') ? 'razor'
    : languageOf[id] ?? (lines.every(line => /^\s*"/.test(line)) ? 'json' : lines.some(line => /[;{]$|^#:/.test(line)) && !first.startsWith('<#') ? 'csharp' : 'text')
}

for (const language of written) {
  const translate = language.xliff ? translations(language.xliff) : key => {
    if (!english.has(key)) throw new Error(`No text ${key}`)
    return english.get(key)
  }
  // The key can have another kind of text around it, such as "\n\n" between two.
  const fill = (text, resolveKey) => text.replace(/\\n/g, '\n').replace(keys, (_, resource, percent) => resolveKey(resource ?? percent)).replaceAll('${OpenAvalonVersion}', openAvalon).replace(/\$\{Key:(\w+)\}/g, (_, name) => shortcut(name, language.xliff))
  const localize = text => fill(text, translate)
  const [help, menu] = [label(translate('XML.MainMenu.HelpMenu')), label(translate('Walkthrough.Title'))]

  /** A line that is the same in all languages, apart from the texts in its strings, is code. */
  const untranslated = text => {
    const skeleton = line => line.replace(/"[^"]*"/g, '""')
    const own = [''].concat(languages.filter(other => other.xliff).map(other => other.xliff))
    const versions = own.map(name => new Set(fill(text, name ? key => cached(name)(key) : key => english.get(key)).split('\n').map(skeleton)))
    return line => versions.every(version => version.has(skeleton(line))) && !/[:：]$/.test(line)
  }

  const markdown = (text, id) => {
    const isCode = untranslated(text)
    const blocks = []
    for (const paragraph of localize(text).split(/\n{2,}/)) {
      paragraph.split('\n').forEach((line, index) => {
        const last = blocks.at(-1), code = isCode(line)
        if (last && last.code === code && (index > 0 || code)) last.lines.push(...(index === 0 ? [''] : []), line)
        else blocks.push({ code, lines: [line] })
      })
    }
    return blocks.map(({ code, lines }, index) => code ? ['```' + kind(lines, blocks[index - 1]?.lines.at(-1), id), ...lines, '```'].join('\n') : lines.map(escape).join('  \n')).join('\n\n')
  }

  const translated = path => existsSync(resolve(root, language.folder, path))
  // An article that this language does not have yet is there in English.
  const heading = path => {
    const file = resolve(root, translated(path) ? language.folder : '', path)
    return existsSync(file) ? /^# (.+?)(?: \{#[^}]*\})?$/m.exec(readFileSync(file, 'utf8'))[1] : undefined
  }
  const list = []
  const lines = new Map()

  walkthroughs.forEach((walkthrough, index) => {
    if (walkthrough.group !== walkthroughs[index - 1]?.group) {
      const { name, title } = groups[walkthrough.group]
      const anchor = name.replace(/(?<=.)[A-Z]/g, letter => `-${letter}`).toLowerCase()
      list.push(...(index > 0 ? [''] : []), `## ${escape(localize(title))} {#${anchor}}`, '', `| ${language.name} | ${language.content} |`, '|---|---|')
    }
    const title = escape(localize(walkthrough.title))
    const link = path => posix.relative(`${language.folder}manual/walkthroughs`, (translated(path.split('#')[0]) ? language.folder : '') + path)
    const page = [`<!-- ${language.generated} -->`, `# ${title}`, escape(localize(walkthrough.description)),
      language.intro(help, menu, title) + (walkthrough.desktop ? (language.space ?? '') + language.desktop : '')]
    walkthrough.steps.forEach((step, index) => {
      page.push(`## ${index + 1}. ${escape(localize(step.heading))} {#${step.name}}`, markdown(step.text, walkthrough.id))
      if (step.address) {
        // An address of this site leads to the same language.
        const own = step.address.match(/^https:\/\/opendevelop\.net\/(.+)$/)?.[1]
        page.push(`[${label(localize(step.button))}](${own ? link(own.endsWith('/') ? `${own}README.md` : `${own}.md`) : step.address})`)
      } else if (step.button) page.push(`${language.button}${language.space ?? ''}**${label(localize(step.button))}**`)
    })
    const related = articles[walkthrough.id].filter(path => heading(path.split('#')[0]))
    // Not the page that a step has a link to already.
    const more = related.filter(path => !page.some(part => part.endsWith(`](${link(path)})`)))
    if (more.length > 0) page.push(`## ${language.more} {#read-more}`, more.map(path => `- [${heading(path.split('#')[0])}](${link(path)})`).join('\n'))
    if (related.length === 0) console.warn(`${language.folder}${walkthrough.id}: no article exists yet (${articles[walkthrough.id].join(', ')})`)
    outputs.set(`${language.folder}manual/walkthroughs/${walkthrough.id}.md`, page.join('\n\n') + '\n')
    list.push(`| [${title}](walkthroughs/${walkthrough.id}.md) | ${escape(localize(walkthrough.description))} |`)
    for (const path of related.filter(path => !path.includes('#') && translated(path))) {
      const target = posix.relative(posix.dirname(path), `manual/walkthroughs/${walkthrough.id}.md`)
      lines.set(path, [...lines.get(path) ?? [], `[${title}](${target})`])
    }
  })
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
const removed = written.map(language => `${language.folder}manual/walkthroughs`).filter(folder => existsSync(resolve(root, folder)))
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
