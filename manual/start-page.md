# Start Page and the Help menu

The **Start Page** opens when OpenDevelop starts without a solution or file to open. It lists the solutions you opened before.
The **Help** menu has the links to the project's web pages, the update check and the About window.

These parts were tried on macOS (Apple silicon) with OpenDevelop 5.9.8 and a test version of 6.0.0.

## The Start Page {#the-start-page}

![The Start Page with one recent solution](images/start-page.png)

The page is a tab in the document area. From top to bottom it shows:

- A banner with the product name and, at the bottom right, the version. In the version that I tried, the line read `OpenDevelop 6.0.0`. The
  screenshot was taken with a test build, so its version line is longer.
- The **Choose Project** box. It lists your recent solutions with the columns Name, Modified and Location. According to the program code, the list is
  hidden when no recent solution still exists on disk; I did not try this.
- The buttons **Open solution** and **New solution**, which run the IDE's Open Solution and New Solution commands.
- At the bottom, the copyright notice and the statement that OpenDevelop is licensed under the MIT License.

### Open the page again {#open-the-page-again}

Choose **View > Show start page**. The page opens at startup only when nothing else is loaded. According to the program code, a solution or a file that
you pass on the command line counts as loaded, and then there is no Start Page; I did not try this. I did not find a setting that turns the page off.

### Open a recent solution {#open-a-recent-solution}

Select the line and press Enter. The solution opens and the Start Page closes by itself. I tried this with the TipCalculator sample: the
Projects pad showed the solution a few seconds later.

A double-click on the line is also set up to open it. In the test the double-click only selected the line, so it is not confirmed. A
right-click on a line opens a menu. I could not read or use the menu in the test, so it is not described here.

### Not tried {#not-tried}

The **Open solution** and **New solution** buttons, the right-click menu of the list, and the page on Windows and Linux.

## The Help menu {#the-help-menu}

The menu has these entries:

| Entry | What it does |
|---|---|
| Context help (F1) | Dimmed in the test, where nothing was open. Not tried otherwise. |
| Help Topics (Alt+F1) | Opens `https://github.com/lextudio/OpenDevelop/blob/master/README.md` in your browser, according to the menu definition. I did not click it. |
| Web | A list of links, see below. |
| Check for Updates... | Looks for a newer release. See [Installation](installation.md#updates). |
| About... | Opens the About window. |

OpenDevelop 5.9.8 has no help viewer of its own: the **Help Topics** entry opens a web page.

### The Web submenu {#the-web-submenu}

The links are OpenDevelop on GitHub, Documentation, Downloads, Report an Issue, Contributing, Third-Party Notices and Sponsor OpenDevelop, and then
the projects that OpenDevelop builds on: AvalonEdit, AvalonDock, ILSpy, LibreWPF and SharpDbg. The entries and their web addresses come
from the menu definition. I did not open them.

### The About window {#the-about-window}

**Help > About...** opens **About OpenDevelop**. Its **About** tab says what OpenDevelop is and lists the version, the .NET version,
the operating system, the culture, whether the process is 32 or 64 bit, and the memory used. The **Version Info** tab was not opened.
Below the tabs it shows the version and the copyright. Quote this window when you report a problem; see
[Troubleshooting](troubleshooting.md).
