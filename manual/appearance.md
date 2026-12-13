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

**Tools > Options > Text Editor > Syntax Theme** chooses the colors of the code in every file that has colors, C# included.
You choose one theme for the light IDE themes and one for the dark ones. The editor changes between them with the IDE, and a
new choice applies at once.

| For | Themes |
|---|---|
| Light IDE themes | AtomOneLight, HighContrastLight, Light, LightPlus (the default), QuietLight, SolarizedLight, VisualStudioLight |
| Dark IDE theme | Abbys, AtomOneDark, Dark, DarkPlus (the default), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

You cannot change the color of one kind of code, such as keywords, and you cannot add a theme of your own, for example
one from VS Code.

**Tools > Options > Text Editor > Highlighting** changes the colors around the code: the background and normal text, the
selection, line numbers, markers and the column ruler. Its import button takes these colors from a Visual Studio
`.vssettings` file and ignores the colors of the code. The import was not tried.

These settings only change colors. Completion, errors and navigation do not depend on them.

## If a file has no colors

The language of a file is recognized by its extension, so check that first. A solution in Restricted Mode has only basic
coloring; see [Your first project](first-project.md#open-a-project-you-already-have).
