# Aspire

[Aspire](https://aspire.dev/) starts a set of services from one C# project, the **AppHost**. The Aspire AddIn creates such
apps and runs them from OpenDevelop, with your own `aspire` command-line tool.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need {#what-you-need}

- The **Aspire CLI**. See [how to install it](https://aspire.dev/get-started/install-cli/). I used version 17.0.2.
- The .NET SDK.
- Docker or Podman only for resources that run in containers, such as a Redis cache.

OpenDevelop looks for `aspire` in the path of **Tools > Options > Tools > Aspire**, then in the variable `OD_ASPIRE`,
then in `PATH` and the usual install folders. The CLI uses the .NET SDK that you chose in **Tools > Options > .NET SDK**.
In a folder that you do not trust, **Add Aspire Support**, **Run** and **Add an Integration** do not run.

## Start with Aspire {#start-with-aspire}

**A new app.** Choose **File > New Aspire App...**, or the same button in the Aspire window. Give a folder and a name.
OpenDevelop creates the Aspire starter solution (an AppHost, service defaults, a web front end and an API), opens it and
makes the AppHost the startup project. The first time also downloads the templates.

**An existing solution.** Choose **Add Aspire Support...** in the context menu of the solution, or of a web project, and
select the projects that Aspire starts. A new AppHost project is added to the solution and becomes the startup project.
If the solution has an AppHost already, the projects are added to it. Your service projects are not changed. To connect
one service to another, use `WithReference` in the AppHost's source yourself.

## Run with F5 {#run-with-f5}

With the AppHost as the startup project, **F5** starts the AppHost and its .NET services from the IDE, without the
`aspire` command. Containers and other programs are still started by Aspire.

- The debugger attaches to every service that has a breakpoint, or uses a library that has one, from the program's start.
  It debugs the AppHost if the AppHost has a breakpoint. With no breakpoint, nothing is debugged and the Aspire window says
  so.
- To debug only one project, right-click it in the Aspire window and choose **Debug This Project on F5**.
- When more than one program is debugged, see [Debug several programs](debugging.md#debug-several-programs).
- **Ctrl+F5** runs everything without the debugger. **Shift+F5** stops the AppHost and every service.
- A service that is outside the solution, or a single C# file, runs but is not debugged.
- The browser does not open by itself. Use **Open the Aspire Dashboard** in the Aspire window.
- The AppHost's output is in the Output pad, category **Aspire**. If you debug the AppHost, the Debug output also has it,
  with the dashboard's login token. Remove the token before you share that output.

## The Aspire window {#the-aspire-window}

Open it with **Tools > Aspire...**. The line under the tool bar shows the CLI version, the AppHost and whether it runs.

| Button or menu item | What it does |
|---|---|
| **Run** | Runs `aspire run` in the Terminal. The list then shows the resources with their state, health and endpoints. |
| **Stop** | Stops the AppHost and its resources. |
| **Attach the Debugger** | Attaches to the selected .NET project. Breakpoints work from then on, not from the program's start. |
| **Follow the Selected Resource's Logs** | Opens a Terminal tab with the logs. |
| **Add an Integration** | Runs `aspire add` in the Terminal. |
| **Check Environment** | Runs `aspire doctor` and shows the result in a message. |
| **Open the Aspire Dashboard** | Opens the dashboard in your browser. |

The context menu of a resource can also open it in the browser and start, stop, restart or rebuild it.

## The HTTPS development certificate {#the-https-development-certificate}

**Run** never changes what your computer trusts. If the Terminal says that the HTTPS development certificate is not
trusted and you want to trust it, run this yourself. Your system asks for your password.

```bash
aspire certs trust
```

## Secrets {#secrets}

The command `aspire describe` prints the whole environment of every resource, secrets included. Read its output before
you copy it into a bug report.

## What was tried {#what-was-tried}

On macOS with Apple silicon, a test version of 6.0.0 and Aspire CLI 17.0.2, without a container runtime, through the IDE's
automation. The checks are in `tests/check-aspire.py`.

- **Add Aspire Support** on a solution with two web projects, **Run**, attaching the debugger and stopping at a
  breakpoint, and **Stop**.
- **File > New Aspire App**, run as a command and not clicked with the mouse.
- **Follow Logs** and **Add an Integration** opened their Terminal tabs. I did not read the logs or add an integration.

With a later test version, F5 with a breakpoint in each of two services was also tried: both were debugged and stopped at their line,
and **Stop** ended them. The rest of [Run with F5](#run-with-f5) was not tried.

Not tried: the button for a new app, the menu of a single project, the dashboard and endpoint buttons, the result of
**Check Environment**, starting and stopping single resources, the options page, resources in containers, Windows and
Linux.
