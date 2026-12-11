# Windows, pads and layouts

The IDE window is made of **pads** around the editor. The Projects pad, the Properties pad and the Output pad are pads.
A **layout** is an arrangement of them.

Parts of this page come from reading the source of OpenDevelop and were not tried in the IDE. Those parts say so.

## Show and hide a pad

The **View** menu lists the pads: Tools, Outline, Errors, Task List, Output, Properties (F4), Projects, Package Management
Console, WPF Designer Thumbnail View and F# Interactive. The **Tools** item under it holds more: Search Results, Bookmarks,
Definition View, Unit Tests and XPath Query. The **Debug** item holds the pads for debugging: Breakpoints, Callstack, Console,
Loaded modules, Local variables, Threads and Watch. **Terminal** is also in the View menu.

A pad that is not open does not show in the window. Choose its item in the View menu to show it. The close button in the title
bar of a pad hides it again. In a fresh window the Outline pad is hidden on the left side and the Search Results, Bookmarks and
Definition View pads are hidden at the bottom.

Reading the source, the title bar of a pad has three buttons:

- The arrow opens a menu with the commands Float, Detach to window, Dock, Auto hide and Hide. Check the exact names on
  screen.
- The pin turns auto hide on and off. A pad that hides automatically collapses to the edge of the window.
- The cross closes the pad.

Drag a pad to another side of the window or let it float. The docking library supports this and nothing in OpenDevelop turns
it off; it was not tried. There is no command that resets a single pad.

## Layouts

The list in the toolbar, which says **Default layout**, chooses a layout.

| Layout | What it is |
|---|---|
| Default layout | The normal arrangement. |
| Debug layout | The arrangement for debugging. The IDE switches to it when a debug session starts. |
| Plain layout | A layout that names no pads. Pads that are already open stay open, so do not expect an empty window. Changes to it are not saved. |
| Your own layouts | Layouts that you added. |

When a debug session ends, the IDE goes back to the Default layout, not to the layout that you used before.

The IDE saves the arrangement of each layout, under the name of the layout, when you switch to another layout and when you close
the IDE. It does not remember which layout you chose: it starts in the Default layout.

Choosing **&lt;Reset to defaults&gt;** at the end of the list asks first. Then it deletes the saved copies of the built-in layouts
and loads the Default layout. Layouts that you added are kept.

Switching between the layouts Default, Debug and Plain was tried through the IDE's automation, not with the list.

### Adding a layout

**&lt;Edit&gt;** at the end of the list opens the window **Edit layouts**. Type a name, press **Add layout** and then OK. The new
layout starts as a copy of the Default layout, not of your present arrangement. It is not chosen; choose it in the list.

**Warning.** The window does not show the layouts that you added before: its list starts empty. When you press OK, layouts that are not in the list are removed. If you add a second layout, the first one is lost. Cancel does not change anything. Deleting a layout in this window does not work reliably. This is a defect of OpenDevelop that has been reported; this page does not cover deleting.

## Full screen

**View > Fullscreen** makes the window cover the whole primary screen without a frame. Choose it again to leave. It has no
shortcut. This comes from the source; how it looks on macOS was not checked.

## Where layouts are stored

The layouts are files in the folder `layouts` of the settings folder:

| System | Folder |
|---|---|
| macOS | `~/Library/Application Support/ICSharpCode/SharpDevelop5/layouts` |
| Windows | `%APPDATA%\ICSharpCode\SharpDevelop5\layouts` |
| Linux | `~/.config/ICSharpCode/SharpDevelop5/layouts` |

Only the macOS path was checked. `Default.xml` and `Debug.xml` hold the built-in arrangements, and the layouts that you added
have generated file names that are listed in `LayoutConfig.xml`. The toolbars are in `ToolBarLayout.xml`. The start option
`-configdir:<folder>` moves the whole settings folder.
