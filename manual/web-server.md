---
description: Serve the web version of OpenDevelop from an address of your own. How to deploy it to Cloudflare, what another server has to send, and how to update.
---

# Put the web version on your own server

[ide.opendevelop.net](web.md) gets a new version when we publish one. To decide yourself when it changes, serve the web version from your own address. It
is a folder of finished files, in the repository [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). Everything runs in the visitor's browser, so
the server needs no .NET and no database.

## Choose the address first

- Take a host name of its own, such as `ide.example.com`, with the files at its root. The programs that your users run have the same address as the
  IDE, so do not put another site there.
- Choose the final name before others use it. Browsers keep the projects and settings of your users for one address, so they do not move to another one.
- It needs HTTPS with a certificate that the browsers trust. Only `http://localhost`, for a try on your own computer, works without it.

## Deploy to Cloudflare

1. Fork the repository.
2. In `wrangler.jsonc`, change `routes` to your address, or take it out to use the address that Cloudflare gives you.
3. In Cloudflare's dashboard, create a Worker from your repository, with the name `opendevelop-web`, no build command, and the deploy command `npx wrangler deploy`.

Each push then deploys the folder `site`. You can also deploy from a computer with Node.js 22 or later:

```bash
npm install
npx wrangler login
npm run deploy
```

Turn off what changes files on the way, such as Rocket Loader and Email Address Obfuscation.

## Use another server

Any server for static files works if it sends the folder `site` with these headers. They are in the file `_headers`, which Cloudflare reads and most
other servers do not, so enter them in the configuration of your server.

| For | Header | Why |
|---|---|---|
| Every file | `Cross-Origin-Opener-Policy: same-origin` | The page shares memory with its workers |
| Every file | `Cross-Origin-Embedder-Policy: require-corp` | The same |
| `.wasm` files | `Content-Type: application/wasm` | The browser compiles them while they arrive |
| `parts` in the folder `v-...` | `Content-Encoding: zstd` | These files are compressed already. The server must not compress them again |
| `index.html` | `Cache-Control: no-cache` | The browser asks for a new version each time |
| The folder `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Its files never change. A new version has a new folder |

A missing file must get the answer 404, without the last header. Otherwise the browser would keep that answer.

## Check it

Open your address in Chrome or Edge. If the two `Cross-Origin` headers are missing, the page says so before the large download starts. Then open the sample `Menu`
and press Ctrl+F5, as in [Try a sample](web.md#try-a-sample). This also tests the .NET SDK, which the browser downloads only then.

## Update

Take the new commits of the repository into your fork. On another server, copy the new `v-...` folder first and `index.html` last, so that nobody gets a page whose files are
not there yet. Leave the old folder in place for a while, for the tabs that are still open.

## What you are responsible for

You run this server, so its logs and its privacy notice are your matter. The [privacy page](../privacy.md#opendevelop-in-the-browser) of this site is
about ide.opendevelop.net only. Your users' browsers also contact nuget.org, or the package sources that they added, when packages are restored.

The licenses of everything in the site are in its folder `licenses`. Leave that folder in place.

This page follows the README and the files of the repository. I did not deploy a copy myself.
