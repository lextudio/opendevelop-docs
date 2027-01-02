# Web projects

OpenDevelop creates, builds and runs the ASP.NET Core project types of the .NET SDK. This page shows what each one gives you
and how to run it. The steps are the same for all of them, so they come first.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first web page](walkthroughs/first-web-page.md), [Write a web app with Blazor](walkthroughs/first-blazor-app.md), [Write a web API](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Create, run and stop {#create-run-and-stop}

1. Choose **File > New > Solution**, search for the template (see [Project types and languages](templates.md)), enter a name,
   check the location, and choose **Create**.
2. Check the ports in `Properties/launchSettings.json`. See [Set the ports](#set-the-ports).
3. Choose **Build > Build Solution**.
4. Choose **Debug > Run without debugger**. The app starts with `dotnet`. The server prints the address it listens on, for
   example `Now listening on: http://localhost:5101`. Where that text shows in the IDE was not checked for this page.
5. Open that address in a browser. If the launch profile in `launchSettings.json` has `"launchBrowser": true`, the page opens by itself as soon as the server
   answers. **Debug > Run** does this too. The OpenDevelop developers tested this; I did not try it.
   The browser also opens when the program writes nothing while it starts. To have the server run the start page first, so that a breakpoint there stops before the browser opens, select
   **Request the start page before the browser opens** on the **ASP.NET Core Launch** page of the project options. It is off by default.

To stop on a breakpoint, start with **Debug > Run** instead. See [Debug a web app](#debug-a-web-app).

## Set the ports {#set-the-ports}

`Properties/launchSettings.json` holds the addresses that the app listens on, one list for each profile (`http` and
`https`). In the version used for this page, a project created in OpenDevelop can get the port `0` in every address:

```json
"applicationUrl": "http://localhost:0"
```

The app then stops at start with the message "Dynamic port binding is not supported when binding to localhost". This was seen
with **ASP.NET Core Web API**. Look at the file in any web project that you create, and replace a `0` with a fixed number, for
example:

```json
"applicationUrl": "http://localhost:5100"
```

In the `https` profile the value has two addresses, for example `"https://localhost:7100;http://localhost:5100"`. Save the
file before you run the project. The other projects on this page were run with ports that were set to fixed numbers in this
way.

## The project types {#the-project-types}

| Template | What you get | Run it, then |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` that answers every request with a text | `GET /` returns `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` with a `/weatherforecast` endpoint, an `.http` file, an OpenAPI document | `GET /weatherforecast` returns JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` with `.cshtml` pages and their `.cshtml.cs` classes | `GET /` returns the Home page |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` and `Views/` | `GET /` returns the Home page |
| **Blazor Web App** | `Components/` with `App.razor`, a layout and pages such as `Counter.razor` | `GET /` returns the app's page |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; runs in the browser | `GET /` returns the page that loads the app |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` and `Services/GreeterService.cs` | answers gRPC clients |
| **Worker Service** | `Program.cs` and `Worker.cs`; no web page | logs a line every second |

Each of them builds and starts from OpenDevelop. A section for each follows, then the features that all of them share.

### Web API {#web-api}

`Program.cs` maps `GET /weatherforecast`, which returns a list of five forecasts as JSON. In the Development environment the
template also serves an OpenAPI document at `/openapi/v1.json`. The project has a `.http` file with a sample request.

### Razor Pages and MVC {#razor-pages-and-mvc}

Both produce pages on the server. A Razor Pages project keeps each page as a `.cshtml` file with a `.cshtml.cs` class beside it,
and a shared layout in `Pages/Shared`. An MVC project has `HomeController` in `Controllers/` and one view for each action in
`Views/Home`.

### Blazor {#blazor}

A **Blazor Web App** renders its components, such as `Counter.razor`, on the server. A **Blazor WebAssembly Standalone App**
has no server code of its own: the browser downloads the .NET runtime and runs the components. In both, a component is a
`.razor` file with markup and a `@code` block. The editor treats `.razor` files as Razor, and `.razor.css` files as CSS.

### gRPC {#grpc}

The service is described in `Protos/greet.proto`, and `Services/GreeterService.cs` implements it. A plain request from a
browser to the service address gets the answer `400 Bad Request`, because the address speaks gRPC and not ordinary HTTP. Use a
gRPC client to call it. No client was tried for this page.

### Worker Service {#worker-service}

A worker service is a program that runs in the background and has no web page. `Worker.cs` holds a loop that logs the time
once a second, and `Program.cs` starts it. Run it with **Debug > Run without debugger**; the log lines appear in the console
output of the program.

The New Project window can list two templates with the name **Worker Service**. One of them comes from the Microsoft
identity template package, if that package is installed in your .NET SDK, and is an older, different project. Select the entry
whose short name is `worker`; the window shows the short name below the template's description.

## Debug a web app {#debug-a-web-app}

Put a breakpoint in the code that handles a request, for example on a line in the `/weatherforecast` handler of a Web API
project, and choose **Debug > Run**. When the app is up, send a request from a browser or from the `.http` file. The debugger
stops on the line and the **Locals** pad shows the variables of the handler. In a Web API project that was tried, the pad listed
`index` and `summaries`. Continue with the commands described in [Debugging](debugging.md).

The page's own code is debugged in Chrome, Edge or Chromium. Arc is not supported. To use
another Chromium browser, set the variable `CHROME_PATH` to its program before you start OpenDevelop. I have not tried this.

The browser starts with a new, empty profile, so you are not signed in to any site there. Edge opens as a guest, because it otherwise signs in with the work account of Windows and synchronizes your data. OpenDevelop deletes the profile when debugging ends.
I read this in the code and have not tried it.

## Debug in Firefox {#debug-in-firefox}

The AddIn **Firefox debugger**, from [Extra AddIns](extra-addins.md), debugs a page in Firefox and in browsers built on it. It
needs [Node.js](https://nodejs.org/). It is for a folder that you opened with its `.vscode/launch.json` file. Add a
configuration with `"type": "firefox"` and `"request": "launch"`, with `"file"` for a page on disk, or `"url"` and `"webRoot"`
for a page from a server. Then choose **Debug > Run**. An `attach` configuration is not supported. A breakpoint in code that runs
while the page loads can be missed the first time. Reload the page.

On Ubuntu, Firefox is a snap and cannot read the temporary profile. Debugging then ends with "connect ECONNREFUSED" and Firefox
stays open. Set `"tmpDir"` in the configuration to a folder in your workspace.

The developers debugged a page with an earlier build on macOS with Zen. I have not tried it.

## Editing the files of a web project {#editing-the-files-of-a-web-project}

The editor colors `.razor` files as Razor, `.razor.css` files as CSS and `.cs` files as C#. Code completion inside `.razor` and `.cshtml` files and Hot Reload of a
running web app were not tried for this page.

## Publish {#publish}

In the **Projects** pad, right-click the web project and choose **Publish to Folder...**. The command is there for ASP.NET Core
projects. Other programs have [**Publish…**](publishing.md) instead. According to the code behind it, it asks for a profile, a configuration and an output folder (the default is
`bin/Release/publish`), runs `dotnet publish`, and opens the folder when it succeeds. It can read `.pubxml` profiles. A publish
was not run for this page. For other targets, such as containers or cloud services, run `dotnet publish` with the options
that the target needs in the [Terminal](terminal.md).

## Not covered {#not-covered}

Other web templates in the New Project window, for example the ones with Microsoft identity, Angular or React, were not run for
this page.
