# Fonts, colors and themes

## Theme of the IDE

Choose the theme of the windows and menus in **Tools > Options > General > IDE theme**: Visual Studio Light, Dark or Blue.

From 6.0.0 RC11, the title bars of the window and the dialogs follow the theme on Windows. On Windows 10 they are only light or dark. On Linux they follow it where the desktop
lets the program choose. I did not try this.

From 6.0.0 RC12, the title bar of a dialog on macOS is light or dark with the theme too. Before, it followed the system.

On macOS, **Tools > Options > General > macOS Window** decides whether the menu is in the macOS menu bar and whether the
window is translucent.

## Questions and warnings {#message-boxes}

From 6.0.0 RC12, the boxes with questions and warnings follow the theme. Press Y or N to answer a yes-or-no question, and Ctrl+C to copy the text, for example for a bug report. Escape cancels, but a question that has only **Yes** and **No**
stays open. I have not tried this yet.

## Editor font

Choose the font and its size in **Tools > Options > Text Editor > General**. The same page turns ligatures on. The editor
font does not change menus and pads.

The default is OpenMono, which comes with OpenDevelop, so it does not have to be installed. The terminal has its own font, in
**Tools > Options > General > Terminal**.

In 6.0.0 RC7 and older, opening a page with a font list can take several gigabytes of memory on a computer with many fonts. From RC8, it takes much less.

To use another font, install it in the operating system first:

- Windows: choose **Install** in the context menu of the font file.
- macOS: open the file in Font Book.
- Linux: copy the file to `~/.local/share/fonts` and run `fc-cache`.

Restart OpenDevelop if the font is not in the list. Choose a monospaced font, or the columns of the code do not line up.
Characters that the font does not have, such as Chinese or emoji, are shown in another font.

Note that

- On Windows, OpenDevelop uses ClearType.
- On macOS, OpenDevelop uses Core Text for small text in the editor, menus and pads.
- On Linux, OpenDevelop uses FreeType. If the system FreeType library is missing, OpenDevelop uses the built-in renderer.

## Colors of the code

**Tools > Options > Text Editor > Syntax Theme** chooses the colors of the code in every file that has colors, C# included.
You choose one theme for the light IDE themes and one for the dark ones. The editor changes between them with the IDE, and a
new choice applies at once.

| For | Themes |
|---|---|
| Light IDE themes | AtomOneLight, HighContrastLight, Light, LightPlus (the default), QuietLight, SolarizedLight, VisualStudioLight |
| Dark IDE theme | Abbys, AtomOneDark, Dark, DarkPlus (the default), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

The theme also colors the names that the language service knows, such as classes, methods, parameters and fields.

### Your own syntax themes

Custom syntax themes are new in 6.0.0 RC3. They are on the page **Tools > Options > Text Editor > Custom Syntax Themes**.
Each theme has a name, and it is kept until you delete it. It appears under **Syntax Theme** as "*name* (custom)", on the
light or the dark side.

To change some colors of a theme you like:

1. Choose the theme under **Syntax Theme**.
2. On **Custom Syntax Themes**, choose **Copy current...** and give the copy a name.
3. Choose **Edit colours...**. Each item, such as Comment, Keyword or class name, has a color (`#RRGGBB`), a **Bold** box
   and **Reset**. An empty color keeps the color of the theme.
4. Choose the copy under **Syntax Theme**.

To bring in a theme from another editor, choose **Import...** on **Custom Syntax Themes** and give the theme a name. Every
import makes a new theme. The import takes:

| File | Notes |
|---|---|
| Visual Studio `.vssettings` | The colors of the code. The background of Plain Text decides light or dark. Colors set to automatic come from the Visual Studio Light or Dark theme. |
| Visual Studio `.vstheme` | Only the Text Editor colors. The format has no bold, so nothing is bold. |
| VS Code color theme `.json` | Its `type` decides light or dark. A kind of code that the theme leaves without a color gets the color of Light+ or Dark+, not the plain text color. |

A VS Code extension (`.vsix`) is not read. Unpack it and import the `.json` file from its `themes` folder. A `.tmTheme`
file is not read either.

**Rename** and **Delete** are on the same page; Delete asks first. If you delete the theme that is in use, the editor goes
back to LightPlus or DarkPlus.

These steps were checked in 6.0.0 RC3 on macOS through the IDE's automation, not by hand. The **Edit colours** window itself was not opened.

**Tools > Options > Text Editor > Highlighting** changes the colors around the code: the background and normal text, the
selection, line numbers, markers and the column ruler. Its import button takes these colors from a Visual Studio
`.vssettings` file and ignores the colors of the code. The import was not tried.

These settings only change colors. Completion, errors and navigation do not depend on them.

## If a file has no colors

The language of a file is recognized by its extension, so check that first. A solution in Restricted Mode has only basic
coloring; see [Your first project](first-project.md#open-a-project-you-already-have).
