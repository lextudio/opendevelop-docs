# Fonts, colors and themes

## Theme of the IDE

Choose the theme of the windows and menus in **Tools > Options > General > IDE theme**: Visual Studio Light, Dark or Blue.

On macOS, **Tools > Options > General > macOS Window** decides whether the menu is in the macOS menu bar and whether the
window is translucent.

## Editor font

Choose the font and its size in **Tools > Options > Text Editor > General**. The same page turns ligatures on. The editor
font does not change menus and pads.

The default is OpenMono, which comes with OpenDevelop, so it does not have to be installed. The terminal has its own font, in
**Tools > Options > General > Terminal**.

To use another font, install it in the operating system first:

- Windows: choose **Install** in the context menu of the font file.
- macOS: open the file in Font Book.
- Linux: copy the file to `~/.local/share/fonts` and run `fc-cache`.

Restart OpenDevelop if the font is not in the list. Choose a monospaced font, or the columns of the code do not line up.
Characters that the font does not have, such as Chinese or emoji, are shown in another font.

## Colors of the code

**Tools > Options > Text Editor > Syntax Theme** sets the colors for files that are colored by a TextMate grammar, such as
Razor files. There is one theme for the light IDE themes and one for the dark ones, and the editor changes between them with
the IDE.

**Tools > Options > Text Editor > Highlighting** changes single colors.

These settings only change colors. Completion, errors and navigation do not depend on them.

## If a file has no colors

The language of a file is recognized by its extension, so check that first. A solution in Restricted Mode has only basic
coloring; see [Your first project](first-project.md#open-a-project-you-already-have).
