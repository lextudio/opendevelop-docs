# Contributing

Thanks for helping to improve the OpenDevelop documentation.

- **Wrong, unclear or missing documentation:** open a pull request here, or an issue in
  [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). This repository does not take issues.
- **Questions, ideas and bugs about OpenDevelop or its API:** open an issue in
  [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose), where the code is.
- **Your own extension:** this repository is not the place to publish it. See
  [Packaging and publishing](extensibility/publishing.md).

## Writing

Write short sentences in plain English, and explain one task at a time.

Write in your own words. Do not copy or adapt text from Microsoft Learn: its terms do not allow that. Links to it are fine.
The same holds for old SharpDevelop documentation, which describes a different program by now.

## Kinds of pages

Every part of the site follows the four kinds of documentation of [Diátaxis](https://diataxis.fr/), the method that Canonical
also uses. Decide which kind a new page is before you write it, and keep each page to one kind:

| Kind | The reader wants to | Write |
|---|---|---|
| Tutorial | learn by doing | one path from start to finish that always works |
| How-to guide | get one task done | the steps, without background |
| Reference | look up a fact | complete lists and tables, in a fixed order |
| Explanation | understand why | background, design and trade-offs |

The top of the site stays arranged by product: the manual, extensibility, the UI framework, DevFlow and history. Inside each
part, the sidebar groups the pages by kind, and the part's first page lists them the same way. A part does not need all
four kinds: write a page when there is something to say, not to fill a group.

## Keep URLs stable

Other sites, the IDE and GitHub issues link to these pages, so an address must not change:

- Do not move or rename a page file to change its group. The group is set in the sidebar only.
- When you split a page, keep the main part at the old address and link to the new page from it.
- Headings are anchors too. Do not reword a heading that others may link to; if you must, keep the old anchor with
  `{#old-anchor}` after the new heading.
- If a page really has to move, add a redirect from the old address in `public/_redirects`.
- `tests/urls.txt` lists every address and anchor of the site. After `npm run build`, `python3 tests/check-urls.py` fails
  if one of them is gone. When you add pages or headings on purpose, run it with `--update` and commit the new list.
- `python3 tests/check-markup.py` fails if a built page shows Markdown marks, such as `**` around text that should be bold.

## User manual

The manual is in `manual/`. It describes what a user sees and does, not how OpenDevelop works inside. Follow every step in
the IDE before you describe it, and use the names the IDE shows. Write a menu command in bold, with ` > ` between the levels:
`**Build > Build Solution**`. The check below finds these and looks them up in a running OpenDevelop. It also follows the
first-project and debugging pages:

```bash
python3 tests/check-manual.py
```

Add a screenshot only where words are not enough: it has to be replaced whenever the window changes. Take it with the script
below, so that it can be repeated for a new version.

When a page says what a new version can do, add a check with assertions to `tests/check-features.py` and run it on each
release. It drives the IDE's automation, so look at the windows yourself for what they show and which button does what:

```bash
python3 tests/check-features.py
```

After taking screenshots again, compare them with the committed ones and look at those that changed; differences are drawn
in red under `tmp/screenshot-diff/`:

```bash
python3 tests/compare-screenshots.py
```

Put text that differs on every run, such as times and the caret, in `tests/screenshot-masks.json`. Do not mask a control that
moves or a list that changes its order: that is a fault of the IDE to fix.

## Walkthroughs

The pages in `manual/walkthroughs/`, in every language, are generated from the walkthroughs of the IDE. Do not edit them. Change the text in
OpenDevelop, or its translation there, commit it, and run this. It needs Node.js and an OpenDevelop checkout, by default `../OpenDevelop`:

```bash
node scripts/generate-walkthroughs.mjs
```

`scripts/walkthroughs.json` says which articles belong to a walkthrough. The script also writes a line with the links into these articles, between two
comments. A new walkthrough stops the script until it has an entry there. With `--check`, the script only reports what is out of date.
For a release, give the checkout and the tag: `node scripts/generate-walkthroughs.mjs ../OpenDevelop v6.0.0`.

## Features

The pages in `features/` introduce the IDE to people who do not know it yet, often from a search engine. Claim only what the
manual or a test supports, say where something does not work, and give each page a `title` and a `description` of its own.
Other pages get the first paragraph as their description.

## Translations

Do not edit a page in the folder of a language: it is written from the English page and the translations in
`translations/xliff/`, one file for each language. Two kinds of pages are different: the home pages in `zh-hans/` and `zh-hant/`
are written by hand, and the walkthroughs come from the IDE, as described above.

The tool is [LeXtudio.Translation.Sdk](https://github.com/lextudio/translation-sdk); its README explains all commands. It needs
the .NET SDK. After a change of an English page:

```bash
dotnet build translations/Docs.transproj
node scripts/generate-walkthroughs.mjs
```

A text that has no translation yet is written in English, and a page of which less than 80 % is translated is not written; links
then lead to the English page. To translate, edit the XLIFF file in the Translator of OpenDevelop or in another XLIFF editor, or
use these for German, for example, with your own name:

```bash
dotnet build translations/Docs.transproj -t:TranslationStatus
dotnet build translations/Docs.transproj -t:TranslationTodo -p:TranslationLanguage=de
dotnet build translations/Docs.transproj -t:TranslationApply -p:TranslationLanguage=de -p:TranslationPerson="Your Name"
dotnet build translations/Docs.transproj -t:TranslationCheckNames -p:TranslationLanguage=de
```

`TranslationTodo` writes the open texts to `translations/obj/todo.de.json`, and `TranslationApply` takes them from there. Use the names
of menus and windows that the IDE shows in that language; `TranslationCheckNames` compares them with an OpenDevelop checkout beside
this one. Give every English heading a fixed address, `## Start {#start}`, so that links to it work in all languages. Traditional Chinese
is written with the terms of Taiwan, not converted.

English is at the root. Every other language has a folder named by its language tag in lower case: `de/` would be German. The
folder is part of the address, so do not rename it once it is published. To add a language, add it to
`translations/Docs.transproj` and `scripts/generate-walkthroughs.mjs`, and its words to `.vitepress/languages.ts` and
`.vitepress/theme/texts.ts`. It is on the site as soon as its folder has an `index.md`. The build
links each page to the versions of it that exist, and the sidebar shows the English page for one that is missing. The `notice`
in `texts.ts` says that no native speaker has checked the pages; take it out when somebody has.

## UI framework

The pages are in `ui-framework/`. They explain how to start; details that change often belong in the repositories of
OpenAvalon. This script follows the steps of the pages in OpenDevelop with the programs in
`ui-framework/samples/`, and replaces the pictures there and in `manual/images/`:

```bash
python3 tests/take-screenshots.py
```

The Chinese pages have their own pictures. Run the script with `OD_DOCS_LOCALE=zh_CN.UTF-8` or `zh_TW.UTF-8`, and the
pictures go to `zh-hans/` or `zh-hant/`. Pictures of the running mobile apps have no IDE text and are shared.

## History

The history is in `history/`. Give a source for every fact: a commit, a release, or a public page. Write down what happened,
and leave out guesses about why. If you were part of it, your own account is welcome; say in the pull request that it is
yours.

## Extensibility guides

The guides are the Markdown files in `extensibility/`. Take code from a sample, or compile it yourself first.

## API reference

Do not edit `extensibility/reference/`. It is generated from the comments in the OpenDevelop source code, so a correction
belongs in
[OpenDevelop](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Extensibility/OpenDevelop.Extensibility). To
generate it again from a checkout beside this one:

```bash
scripts/generate-reference.sh ../OpenDevelop
```

## Diagrams

Draw diagrams and flow charts with [D2](https://d2lang.com), not with characters in a code block. Keep the source next to
the page, in a `diagrams` folder, and commit the SVG it makes: the site and GitHub show the SVG, so only the author needs
`d2`. Give the image a text that says what the diagram shows.

```bash
d2 --theme 0 --layout elk --pad 20 --scale 0.8 ui-framework/diagrams/projects.d2 ui-framework/diagrams/projects.svg
```

## Samples

A sample shows one thing, is as small as possible, and builds without warnings. Add it to
`extensibility/samples/Samples.slnx`, to the table in `extensibility/README.md`, and to `tests/run-samples.py`. Then build
and run the samples:

```bash
dotnet build extensibility/samples/Samples.slnx
python3 tests/run-samples.py
```

A sample may be based on code from another project if its license permits that, such as the MIT-licensed
[microsoft/VSExtensibility](https://github.com/microsoft/VSExtensibility). Keep the copyright notice and the license text
with the sample, and say so in the pull request.

## Website

The same files make the website [opendevelop.net](https://opendevelop.net), with [VitePress](https://vitepress.dev). Node.js
22.12 or newer is enough to see it on your own machine, and it updates while you write:

```bash
npm install
npm run dev
```

Write links between pages the way GitHub needs them, such as `../manual/README.md`. `.vitepress/config.mts` adapts them for
the website; it also holds the sidebar, so add a new page there, in the group of its kind. `npm run build` reports links to pages that do not exist. To
check all pages and anchors as Cloudflare serves them:

```bash
npm run build
npx wrangler dev
python3 tests/check-site.py
```

`wrangler dev` keeps running, so use a second terminal for the last command. Cloudflare Workers publishes the site from
`master`: the build command is `npm run build`, the deploy command is `npx wrangler deploy`, and `wrangler.jsonc` has the
settings.

## License

By submitting a pull request, you confirm that you have the right to contribute its content and agree to license it under the
[MIT License](LICENSE).
