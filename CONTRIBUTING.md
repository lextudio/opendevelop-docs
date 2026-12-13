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

## UI framework

The pages are in `ui-framework/`. They explain how to start; details that change often belong in the repositories of LibreWPF,
LibreWinForms, ProGPU and OpenAvalon. This script follows the steps of the pages in OpenDevelop with the programs in
`ui-framework/samples/`, and replaces the pictures there and in `manual/images/`:

```bash
python3 tests/take-screenshots.py
```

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
tools/generate-reference.sh ../OpenDevelop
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
the website; it also holds the sidebar, so add a new page there. `npm run build` reports links to pages that do not exist. To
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
