# Privacy

This page is about the website [opendevelop.net](https://opendevelop.net), which LeXtudio Inc. runs. It is not about the
OpenDevelop program that you install. Last changed on 26 December 2026.

## Google Analytics, only if you accept {#google-analytics-only-if-you-accept}

We would like to know which pages are read, so that we can improve them. The site uses Google Analytics for that, through
Google Tag Manager, but only after you choose **Accept**. Before that, and if you choose **Reject**, your browser does not
contact Google for this site, and the site sets no cookies.

If you accept:

- Google receives the pages you open, how far you scroll, and the links and downloads you choose, with the kind of your browser and
  device, your approximate location, and your IP address.
- Your browser stores the cookies `_ga` and `_ga_4NTTFFSEWG` for up to two years. They tell visits of the same browser
  together.
- Google can process the data in the United States and other countries. See
  [how Google uses this data](https://policies.google.com/technologies/partner-sites).

We see statistics, not your name.

## Change your choice {#change-your-choice}

You can change your choice at any time: <CookieSettings />. If you choose **Reject** after you had accepted, the site stops
Google Analytics and deletes its cookies.

Your browser remembers the choice in its local storage. It is not sent to us. If you delete the data of this site in your
browser, the site asks again.

## Cloudflare {#cloudflare}

Cloudflare delivers this site. Like every web server, it receives your IP address and the address of the page you ask for. See
the [privacy policy of Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop in the browser {#opendevelop-in-the-browser}

The web version runs in your browser at [ide.opendevelop.net](https://ide.opendevelop.net/). The IDE works in your browser and does
not send your code to us. Only when you use Git with GitHub, what you clone and push passes through our server. This section is about that address only. If you use the web version on [somebody else's server](manual/web-server.md), ask those who
run it.

- Your files, your settings and the packages that you restore stay in this browser, in the storage that it keeps for that address. If you
  open a folder of your computer, OpenDevelop reads and changes the files in it, after the browser has asked you.
- While a document has changes that you have not saved, the browser keeps a copy of its text in the same storage, with the names of the open
  solution and files and the place of the cursor. The copy goes when you save or close the document. Text that could not be brought back after
  a crash stays until you delete it.
- Cloudflare delivers the page, as it does this site.
- When you clone, pull or push, your browser sends Git's requests to ide.opendevelop.net, and a small program there, which runs at Cloudflare, passes them on to GitHub. GitHub does not
  answer pages of other sites directly. The names of the repositories, their content and your sign-in pass through that program. The program itself has no code that stores or logs them. It runs at Cloudflare, though, which may keep logs of the requests, with your IP address and the names of the repositories: see
  [Cloudflare's privacy policy](https://www.cloudflare.com/privacypolicy/). You can read
  [its code](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- You sign in on GitHub's own page, with the GitHub App **OpenDevelop Web**, so we never get your password. GitHub gives the page a key for eight hours at most. It is only in the memory of the page, and is gone when you close or
  reload it. In your settings at GitHub, you can take the permission back at any time. See the [privacy statement of GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- After you have signed in, your browser gets your name, your picture and the list of your repositories directly from GitHub.
- Without Git, you need no sign-in, and none of this happens.
- When you restore or search packages, your browser contacts nuget.org and any other package source that you added. They receive
  your IP address and the names of the packages. See the [privacy statement of Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839)
  for nuget.org.
- A program that you run can contact other servers itself.
- There is no Google Analytics in the web version. If you accepted it on opendevelop.net, your browser also sends its two cookies to
  ide.opendevelop.net; we do not use them there.

To delete everything, delete the data of ide.opendevelop.net in your browser. Files in folders of your computer stay.

## Questions {#questions}

Open an issue in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Issues are public, so do not
write personal data into them.
