---
description: Serve the web version of OpenDevelop from an address of your own. How to deploy it to Cloudflare, what another server has to send, and how to update.
---

# Put the web version on your own server

[ide.opendevelop.net](web.md) gets a new version when we publish one. To decide yourself when it changes, serve the web version from your own address. It
is a folder of finished files, in the repository [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web). The IDE runs in the visitor's browser, so
the server needs no .NET and no database. Only [Git](web.md#git) needs a small program on the server, which is ready for Cloudflare.

## Choose the address first {#choose-the-address-first}

- Take a host name of its own, such as `ide.example.com`, with the files at its root. The programs that your users run have the same address as the
  IDE, so do not put another site there.
- Choose the final name before others use it. Browsers keep the projects and settings of your users for one address, so they do not move to another one.
- It needs HTTPS with a certificate that the browsers trust. Only `http://localhost`, for a try on your own computer, works without it.

## Deploy to Cloudflare {#deploy-to-cloudflare}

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

### Git and the sign-in at GitHub {#github-app}

`server.js` in the repository passes Git's requests on to GitHub, and answers the addresses that start with `/open/`. In `wrangler.jsonc`, `GITHUB_APP_ID` and `GITHUB_APP_NAME` name the app of
ide.opendevelop.net, which does not work for your address. Choose one:

- **No sign-in:** take the two values out. Then everybody who can open your site can clone public repositories through it. Private repositories and `git push` do not work.
- **An app of your own:** everybody has to sign in, and private repositories and `git push` work.
  1. [Register a GitHub App](https://github.com/settings/apps/new) with the callback address `https://<your address>/github/signed-in` and the repository permission **Contents: Read and write**. Let any account
     install it, keep the expiration of user tokens on, and turn the webhook off.
  2. Put its client ID into `GITHUB_APP_ID`, and the last part of its public address into `GITHUB_APP_NAME`.
  3. Create a client secret for the app, and add it to the Worker in Cloudflare's dashboard as the secret `GITHUB_APP_SECRET`. Never put it into a file of the repository.

## Use another server {#use-another-server}

Any server for static files works if it sends the folder `site` with these headers. They are in the file `_headers`, which Cloudflare reads and most
other servers do not, so enter them in the configuration of your server. `/open/` and Git do not work there, unless you run `server.js` in some way of your own.

| For | Header | Why |
|---|---|---|
| Every file | `Cross-Origin-Opener-Policy: same-origin` | The page shares memory with its workers |
| Every file | `Cross-Origin-Embedder-Policy: require-corp` | The same |
| `.wasm` files | `Content-Type: application/wasm` | The browser compiles them while they arrive |
| `parts` in the folder `v-...` | `Content-Encoding: zstd` | These files are compressed already. The server must not compress them again |
| `index.html` | `Cache-Control: no-cache` | The browser asks for a new version each time |
| The folder `v-...` | `Cache-Control: public, max-age=31536000, immutable` | Its files never change. A new version has a new folder |

A missing file must get the answer 404, without the last header. Otherwise the browser would keep that answer.

## Check it {#check-it}

Open your address in Chrome or Edge. If the two `Cross-Origin` headers are missing, the page says so before the large download starts. Then open the sample `Menu`
and press Ctrl+F5, as in [Try a sample](web.md#try-a-sample). This also tests the .NET SDK, which the browser downloads only then.

## Update {#update}

Take the new commits of the repository into your fork. On another server, copy the new `v-...` folder first and `index.html` last, so that nobody gets a page whose files are
not there yet. Leave the old folder in place for a while, for the tabs that are still open.

## What you are responsible for {#what-you-are-responsible-for}

You run this server, so its logs and its privacy notice are your matter. With Git, the code and the sign-in of your users pass through it. The [privacy page](../privacy.md#opendevelop-in-the-browser) of this site is
about ide.opendevelop.net only. Your users' browsers also contact nuget.org, or the package sources that they added, when packages are restored.

The licenses of everything in the site are in its folder `licenses`. Leave that folder in place.

This page follows the README and the files of the repository. I did not deploy a copy myself.
