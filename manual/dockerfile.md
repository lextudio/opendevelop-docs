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

## What the language server gives you

With the language server, a Dockerfile has these:

- Problems, in the **Error List** and as squiggles. They go away once the text is fixed.
- Completion, on request and while typing.
- Hover.
- Go to Definition. On `COPY --from=build`, it goes to the stage that is named `build`.
- Formatting, which indents continuation lines.
- Semantic coloring.
- The **Outline** pad.
- Rename. Put the caret on a stage name and press Ctrl+R, or use the **Search** menu. The declaration and its uses, such as
  `COPY --from=...`, change together. The new name may contain `-` or `.` only if the old name does.
- Quick fixes. The light bulb at the caret offers the fixes of the server, for example changing `from` to upper case. This
  needs a Container Manager package that was built with the new SDK.

Find References is not available, because this server does not offer it.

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

On macOS with Apple silicon, with `dockerfile-language-server-nodejs` 0.15.0 found on the `PATH`, in the IDE: problems,
completion, hover, Go to Definition, formatting, semantic coloring and the **Outline** pad worked, also in a file named
`Dockerfile.dev`. The light bulb applied a fix in the editor. A stage was renamed at its declaration and at its use. That
rename went through the language service; the rename dialog itself was not tried. The message for a missing server, its link and finding the server without a restart were tried with a
stand-in for the server.

On Linux, only the tests of the search for the server passed, in a container. The IDE was not tried there. Windows was not
tried at all.
