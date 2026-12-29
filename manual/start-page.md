# Start Page and the Help menu

The **Start Page** opens when OpenDevelop starts without a solution or file to open. It lists the solutions you opened before.
The **Help** menu has the links to the project's web pages, the update check and the About window.

These parts were tried on macOS (Apple silicon) with OpenDevelop 5.9.8 and a test version of 6.0.0.

## The Start Page {#the-start-page}

![The Start Page of an earlier version, with one recent solution](images/start-page.png)

The picture shows an earlier version. In 6.0.0 the page is a tab in the document area with these parts:

- A banner with the logo and the product name and, at the right, the version.
- The **Choose Project** box. It lists your recent solutions. Each entry shows the name, the date of the last change and the path. Solutions that no longer exist
  on the disk are left out.
- The buttons **Open solution**, **New solution** and **Open GitHub Repository...** below the list. If you have signed in to [GitHub](github.md), your name is beside them.
- The section **Learn**. It shows the first [walkthroughs](walkthroughs.md) that you have not finished, as many as the window has room for. Choose one to open its steps, or **All walkthroughs** for the
  whole list. **Hide** removes the section.
- At the bottom, the copyright notice and the statement that OpenDevelop is licensed under the MIT License.

This list is from the program code. I have not seen the final page yet.

### Open the page again {#open-the-page-again}

Choose **View > Show start page**. The page opens at startup only when nothing else is loaded. According to the program code, a solution or a file that
you pass on the command line counts as loaded, and then there is no Start Page; I did not try this. I did not find a setting that turns the page off.

### Open a recent solution {#open-a-recent-solution}

Click the name of the solution, or select its entry and press Enter. The solution opens and the Start Page closes by itself. I tried Enter with the TipCalculator sample: the
Projects pad showed the solution a few seconds later.

A right-click on an entry opens a menu with two commands:

- **Open containing folder in Explorer** shows the folder of the solution in the file manager of your system.
- **Remove from recent projects list** takes the entry out of the list. The files of the solution stay.

### Not tried {#not-tried}

A click on the name of a solution, the buttons, the right-click menu of the list, the section **Learn**, and the page on Windows and Linux.

## The Help menu {#the-help-menu}

The menu has these entries:

| Entry | What it does |
|---|---|
| Context help (F1) | Dimmed in the test, where nothing was open. Not tried otherwise. |
| Help Topics (Alt+F1) | Opens `https://github.com/lextudio/OpenDevelop/blob/master/README.md` in your browser, according to the menu definition. I did not click it. |
| Walkthroughs | Opens the pad with all [walkthroughs](walkthroughs.md). |
| Web | A list of links, see below. |
| Check for Updates… | Looks for a newer release. See [Installation](installation.md#updates). |
| About… | Opens the About window. |

OpenDevelop has no help viewer of its own: the **Help Topics** entry opens a web page.

### The Web submenu {#the-web-submenu}

The links are OpenDevelop on GitHub, Documentation, Downloads, Report an Issue, Contributing, Third-Party Notices and Sponsor OpenDevelop, and then
the projects that OpenDevelop builds on: AvalonEdit, AvalonDock, ILSpy, LibreWPF and SharpDbg. The entries and their web addresses come
from the menu definition. I did not open them.

### The About window {#the-about-window}

**Help > About…** opens **About OpenDevelop**. Its **About** tab says what OpenDevelop is and lists the version, the .NET version,
the operating system, the culture, whether the process is 32 or 64 bit, and the memory used. The **Version Info** tab was not opened.
Below the tabs it shows the version and the copyright. Quote this window when you report a problem; see
[Troubleshooting](troubleshooting.md).
