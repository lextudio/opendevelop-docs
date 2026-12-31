# Menus and tool bars

You can show and hide the tool bars, make your own, and change what is in the menus and on the tool bars. This is new in OpenDevelop 6.0.1.
It is for the desktop version; the web, Android and iPad versions do not have it.

## Open the Customize window {#open}

There are three ways:

- Choose **Tools > Customize...**.
- Right-click a tool bar or the menu row, and choose **Customize...**.
- Click the arrow at the end of a tool bar of the main window, choose **Add or Remove Buttons**, and then **Customize...**.

A change is made at once, so there is no **Cancel**. Close the window with **Close**.

## Show, hide and add tool bars {#toolbars}

The tab **Toolbars** lists the tool bars. The check box of a tool bar shows or hides it.

- **New...** makes a tool bar of your own.
- **Rename...** and **Delete** are for your own tool bars.
- **Reset** brings back a tool bar of the IDE that you have changed. It asks first.

The tool bars in the pads are not in this list, and you cannot change them.

## Change menus and tool bars {#commands}

On the tab **Commands**, choose what to change: **Menu bar** with the menu bar or one of its submenus, or **Toolbar** with a tool bar. The list
shows what is in it.

| Button | What it does |
|---|---|
| **Add Command...** | Puts a command in front of the selected entry. Choose it from a category, or search for it. |
| **Delete** | Takes the selected entry out. |
| **Move Up**, **Move Down** | Moves the selected entry. |
| **Begin a Group** | Puts a separator line in front of the selected entry, or takes it away. |
| **Reset all** | Brings back all menus and tool bars and deletes your own tool bars. It asks first. |

The Delete key takes the selected entry out, too, and Alt with the Up or Down arrow key moves it.

You can add the commands of the main menu, of the tool bars of the main window and of the tool windows. The commands of context menus are not
offered.

A command that you take out of a menu or tool bar keeps its keyboard shortcut. To change shortcuts, choose **Keyboard...**, which opens
**Tools > Options > Keyboard**. See [Keyboard shortcuts](shortcuts.md).

## Buttons of one tool bar {#add-or-remove-buttons}

To change one tool bar quickly, click the arrow at its end and choose **Add or Remove Buttons**. A check mark shows what is on the tool bar.
The list stays open, so you can change several buttons.

## Move a tool bar {#move}

Drag a tool bar by the grip at its left end. You can put it anywhere in a row, also first, or in a row of its own.

## If everything is hidden {#get-back}

Right-click the row of the menu bar and choose **Customize...**. This works also when all tool bars are hidden and all menus are empty.

## Where the changes are kept {#where}

Your changes are in the file `CommandBars.xml` in the [settings folder](windows.md#where-layouts-are-stored). It holds only what differs from
the IDE as it is, so a later version can add commands of its own.
