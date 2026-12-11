# Automate OpenDevelop

OpenDevelop hosts a DevFlow agent. A script can start the IDE, open a project, build it and read the result. The
documentation of OpenDevelop uses this to take its screenshots and to check that every menu command and shortcut that the
manual names exists. The scripts are in the `tests` folder of the
[documentation repository](https://github.com/lextudio/opendevelop-docs).

## Start the IDE for a script

Start the program with these settings:

| Setting | Why |
|---|---|
| Environment variable `DEVFLOW_AGENT_PORT=<port>` | The port of the agent. The default is 9299. |
| Environment variable `OD_TEST_MODE=1` | Skips the splash screen and the first-run questions. |
| Argument `-configdir:<folder>` | A new folder for the settings, so that your own settings are neither read nor changed. |
| Argument `-addindir:<folder>` | Loads one more AddIn from a folder. Optional. |

Pick a free port, wait until the agent answers `GET /api/v1/agent/status`, and wait a few seconds more: a request during
start-up can block the IDE.

## Actions of the IDE

The IDE offers more than 500 custom actions. `GET /api/v1/invoke/actions` lists them. Their names start with `od.`. Some of the
ones that these pages used:

| Action | What it does |
|---|---|
| `od.new-solution-dialog`, `od.new-solution-dialog.create` | Open the New Project window, and fill and submit it. |
| `od.open-solution`, `od.open-file` | Open a solution and a file. |
| `od.build-solution` | Build, and return the errors. |
| `od.run-project`, `od.run-output` | Run the startup project and read its console output. |
| `od.debug.set-breakpoint`, `od.debug.start`, `od.debug.locals` | Debug. |
| `od.menu.describe-path` | List the menu items under an AddIn tree path, such as `/SharpDevelop/Workbench/MainMenu/Build`. |
| `od.unit-test.tree`, `od.unit-test.run` | The Unit Tests pad. |
| `od.forms-designer.*`, `od.wpf-designer.*` | Operate the visual designers. |

An action is called with `POST /api/v1/invoke/actions/<name>` and the body `{"args":[...]}`. In the answer, check `success` and
`returnValue`; silence does not mean success.

The window and control tree of the IDE is at `GET /api/v1/ui/tree`. Its bounds are relative to the content of the window.
Menus and other popups are separate nodes of type `PopupRoot`. `GET /api/v1/ui/screenshot?id=<id>` takes a picture of a window by
its id. On macOS it only shows the windows of the program itself, and a locked screen gives blank pictures.

## The lease in the IDE

The agent of the IDE build that was used for these pages (5.9.8) accepted changing requests without a lease. Newer agents
require one; see [The HTTP API](http-api.md#lease). If a script gets the answer "Another DevFlow session is driving this app",
claim the lease first.
