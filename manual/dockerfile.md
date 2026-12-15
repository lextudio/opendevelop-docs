# Dockerfile highlighting and completion

This is not released yet. It is part of the Container Manager AddIn in the
[opendevelop-addins](https://github.com/lextudio/opendevelop-addins) repository, and it needs an OpenDevelop that is newer
than 6.0.0 RC3. Neither part is published at the time of writing.

OpenDevelop colors Dockerfiles with the AddIn alone. Completion, hover, problems, formatting and the outline need a language
server, which OpenDevelop does not install. You do not need Docker.

## Which files

The AddIn takes these names, in any letter case:

- `Dockerfile` and `Dockerfile.*`
- `Containerfile` and `Containerfile.*`
- `*.dockerfile` and `*.containerfile`

A file whose extension belongs to another language stays with that language. `Dockerfile.cs` is a C# file.

## Install the language server

You need two things:

1. [Node.js](https://nodejs.org).
2. The npm package `dockerfile-language-server-nodejs`, whose command is `docker-langserver`. It is the MIT-licensed
   [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Install Node.js, then run:

```bash
npm install --global dockerfile-language-server-nodejs
```

After that, open any Dockerfile again. You do not have to restart OpenDevelop.

## Where OpenDevelop looks

OpenDevelop looks for the server in this order and stops at the first place that has it:

1. The environment variable `OD_DOCKERFILE_LSP_BIN`, which holds the full path of the server. When it is set, nothing else is
   searched.
2. The `PATH`.
3. On macOS and Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` and the `nvm` versions.
   On Windows: `%APPDATA%\npm` and `Program Files\nodejs`.

OpenDevelop runs the server with the `node` that it finds beside it. So `nvm` works, and you do not have to start OpenDevelop
from a terminal.

## If it is not found

Opening a Dockerfile then adds a message, not an error, to the **Error List**. Its source is **Container Manager**, and it says
whether Node.js or the npm package is missing. The coloring still works.

Choose **Open Help Link** in the context menu of the message to come to this page. Install what is missing, as above, and open a
Dockerfile again.

## What was tried

Only the following was tried, on macOS with Apple silicon, with a stand-in for the language server: the coloring, the message
and its link, finding the server without a restart, and completion.

Not tried: the real npm package, Windows and Linux. Hover, problems, formatting and the outline were not tried either.
