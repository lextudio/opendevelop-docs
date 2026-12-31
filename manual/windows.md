# Windows, pads and layouts

The IDE window is made of **pads** around the editor. The Projects pad, the Properties pad and the Output pad are pads.
A **layout** is an arrangement of them.

Parts of this page come from reading the source of OpenDevelop and were not tried in the IDE. Those parts say so.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Get to know OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Show and hide a pad {#show-and-hide-a-pad}

The **View** menu lists the pads: Tools, Outline, Errors, Task List, Output, Properties (F4), Projects, Package Management
Console and WPF Designer Thumbnail View. The **Tools** item under it holds more: Search Results, Bookmarks,
Definition View, Unit Tests and XPath Query. The **Debug** item holds the pads for debugging: Breakpoints, Callstack, Console,
Loaded modules, Local variables, Threads and Watch. **Terminal**, [C# Interactive and F# Interactive](interactive.md) are also in the View menu.

A pad that is not open does not show in the window. Choose its item in the View menu to show it. The close button in the title
bar of a pad hides it again. A pad that you hid opens at its own side again, such as the Terminal at the bottom. In a fresh window the Outline pad is hidden on the left side and the Search Results, Bookmarks and
Definition View pads are hidden at the bottom.

Reading the source, the title bar of a pad has three buttons:

- The arrow opens a menu with the commands Float, Detach to window, Dock, Auto hide and Hide. Check the exact names on
  screen.
- The pin turns auto hide on and off. A pad that hides automatically collapses to the edge of the window.
- The cross closes the pad.

Drag a pad to another side of the window or let it float. The docking library supports this and nothing in OpenDevelop turns
it off; it was not tried. There is no command that resets a single pad.

On macOS and Linux, you can also drag a pad or a document out into a floating window, move that window by its only tab, and dock it again,
also into another floating window. With Wayland on Linux, a program cannot choose where its windows are. So a floating pad opens again at a place that the system
chooses; its size, docking and auto-hide are kept.

When you close the last tab of a group or window, the document that you used before becomes active, so the commands of the **Window** menu
stay available.

## Layouts {#layouts}

A layout is the arrangement of the pads, saved under a name. The layouts are in the **Window** menu of OpenDevelop 6.0:

| Menu item | What it does |
|---|---|
| **Save Window Layout...** | Saves the present arrangement under a name that you type. |
| **Apply Window Layout** | A submenu. It lists **Default layout**, **Decompiler layout** and **Documents only**, and then the layouts that you saved. |
| **Manage Window Layouts...** | Opens a window for your saved layouts. |
| **Reset Window Layout** | Goes back to the standard arrangement. |

From 6.0.1, to get your own arrangement back after **Documents only** or a saved layout, choose the ticked layout again. Changes
that you made to the pads in between are lost.

The older toolbar list that said **Default layout**, and the **&lt;Edit&gt;** entry with its **Edit layouts** window, are not in this
version.

These steps were tried with a test version of 6.0.0 on macOS through the IDE's automation, which does what the menu items do without their windows.
I did not open **Save Window Layout...**, **Manage Window Layouts...** or the **Apply Window Layout** submenu with the mouse; the names in the submenu come from the menu list of the automation:

- With the Projects, Properties and Task List pads open, I saved the layout as `Mine`. Then I hid every pad. The window showed only
  the toolbars and the editor area. Applying `Mine` brought back the three pads where they were.
- **Documents only** hid every pad in the same way.
- Renaming a layout, and deleting it, worked, and the saved list followed. Applying a name that does not exist reported a failure
  and changed nothing.
- **Reset Window Layout** put the Projects, Unit Tests and Tools tabs back on the left, the Properties pad on the right and kept the
  Task List at the bottom, as in the Default layout. The open Task List pad stayed open.

More from the same version:

- A layout that I saved was still listed after I closed the IDE and started it again with the same settings folder, and applying it
  reported success.
- Switching to the **Decompiler layout** put the Projects, Toolbox and Unit Tests tabs on the left, the Search pad
  above the editor, the Properties and Chat tabs on the right, and the Analyze, Error List, Output and Task List pads at the bottom.
- I debugged a small console program to a breakpoint. During the session the active layout was named Debug, and after I stopped the session
  it was Default again.

What I did not try: opening **Save Window Layout...** and **Manage Window Layouts...** with the mouse. When I ran those commands from
the IDE's automation, no window appeared, so I could not see what they look like. The menus themselves are pop-up windows that my
test tool cannot click.

## Full screen {#full-screen}

**View > Fullscreen** makes the window cover the whole primary screen without a frame. Choose it again to leave. It has no
shortcut. This comes from the source; how it looks on macOS was not checked.

## Where layouts are stored {#where-layouts-are-stored}

The saved layouts are files in the folder `layouts/saved` of the settings folder. One file, `Index.xml`, lists them, and each layout
is a file with a generated name, such as `27bb7569974c484eadfeae97ace0019a.xml`. The built-in arrangement is `layouts/Default.xml`.

| System | Settings folder |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5` |

I looked at the files only in the settings folder of a test run on macOS; the Windows and Linux folders come from the source. The start
option `-configdir:<folder>` moves the whole settings folder.
