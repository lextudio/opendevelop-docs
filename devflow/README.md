# DevFlow

DevFlow lets a program or a script look at a running desktop application and operate it: read the tree of its controls, take
a screenshot, click, type, and call functions that the application offers for this purpose. OpenDevelop uses it to test
itself, and it can do the same for your own application.

## How it works {#how-it-works}

An application that includes a DevFlow **agent** starts a small web server on the local machine. The server answers
HTTP requests with JSON. Anything that can send HTTP requests can then use it: a shell script, a test, or an AI coding
assistant. The server listens on `localhost`; it is not meant to be reachable from other computers.

The parts are:

| Part | What it does |
|---|---|
| Agent | A NuGet package that you add to your application. It hosts the web server and knows your UI framework. |
| HTTP API | The requests that an agent answers. See [The HTTP API](http-api.md). |
| Custom actions | Functions in your own code that you mark so that a caller can invoke them by name. |
| Driver | A .NET client library for the HTTP API. |
| Command-line tools | A `devflow` command that wraps the API. Each UI framework has its own tool. |
| Inspector and broker | A browser view of a running application, and a background service that finds the agents on a machine. |

The pages say for each request whether it was run for them. The command-line tools, the inspector and the broker were not
tried at all.

## The agents {#the-agents}

There is one agent package for each UI framework. The sources are in the
[ui-labs repository](https://github.com/lextudio/ui-labs).

| Package | For |
|---|---|
| `LeXtudio.DevFlow.Agent.WPF` | Microsoft WPF |
| `LeXtudio.DevFlow.Agent.WinForms` | Microsoft Windows Forms |
| `LeXtudio.DevFlow.Agent.Wpf.OpenAvalon` | OpenAvalon (WPF) |
| `LeXtudio.DevFlow.Agent.WinForms.OpenAvalon` | OpenAvalon (Windows Forms) |
| `LeXtudio.DevFlow.Agent.Uno` | Uno Platform and WinUI 3 |
| `LeXtudio.DevFlow.Agent.MewUI` | MewUI |
| `LeXtudio.DevFlow.Agent.Jalium` | Jalium |

All of them answer the same requests, so a script that works with one works with the others.

## Where to go next {#where-to-go-next}

- [Add DevFlow to your application](add-to-your-app.md): the package, three lines of code, and a first request.
- [The HTTP API](http-api.md): every request, and the lease that a caller needs before it changes anything.
- [Automate OpenDevelop](opendevelop.md): start the IDE for a script and use the actions that it offers.
