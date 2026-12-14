# Editing code

## Completion

In C# and Visual Basic files, and in other languages that have language support, a list of suggestions opens while you type.
Keep typing to narrow it, use the arrow keys to move, and press Tab or Enter to insert the selected entry.

![The list of suggestions after typing Console.Wri](images/completion.png)

- Ctrl+Space opens the list yourself.
- Ctrl+Shift+Space shows the parameters of the method you are calling.

**Tools > Options > Text Editor > Code Completion** decides when the list opens and which keys insert an entry.

## Light bulb

When OpenDevelop can fix or improve the code at the caret, it shows a light bulb. Click it to see the suggestions. They come
from Roslyn and from the analyzers of your project.

## Moving around

| Go to | Command | Shortcut |
|---|---|---|
| A line, a type or a file | **Search > Go To** | Ctrl+G |
| The definition of a symbol | **Search > Goto Definition** | Ctrl+Enter, or Ctrl+click |
| All uses of a symbol | **Search > Find References** | F12 |
| Derived types and overrides | **Search > Find derived symbols** | F6 |
| Base types and members | **Search > Find base symbols** | Ctrl+F6 |
| The matching brace | **Search > Goto Matching Brace** | Ctrl+B |
| The next tab | **Window > Next Window** | Ctrl+Tab |

A bookmark marks a line that you want to come back to. Ctrl+M sets or removes one, and Ctrl+. and Ctrl+, go to the next and
the previous one. The **Bookmarks** pad lists them all.

## Find and replace

**Search > Find** (Ctrl+Shift+F) and **Search > Replace** (Ctrl+H) search the selection, the current document, all open
documents, the project or the solution. They accept plain text, wildcards and regular expressions. **Find all**
lists every match in the **Search Results** pad. F3 goes to the next match.

## Rename

Put the caret on a symbol and choose **Search > Rename**, or press Ctrl+R. This changes the symbol everywhere in the
solution, unlike find and replace, which only compares text.

## Formatting

The **Edit > Format** menu indents, reformats and comments out code, changes case, sorts lines, and converts between tabs and
spaces. The context menu of the editor also has commands to comment out, indent and reformat the code.

### EditorConfig

If the folder of a file, or one above it, has an `.editorconfig` file, the editor takes these settings from it:

- the indentation style, the indentation size and the tab width;
- `insert_final_newline` and `trim_trailing_whitespace`, when you save.

A setting in the file wins over the same setting in **Tools > Options**. After you change an `.editorconfig` file, choose
**Edit > Format > EditorConfig: Reload**. **Edit > Format > EditorConfig: Show Effective Settings** shows what applies to the
open file.

## Folding

Click the marker at the left of a block to collapse it. Ctrl+Shift+M does the same for the block at the caret, and
Ctrl+Shift+L for all blocks. **Edit > Folding > Show definitions only** collapses the method bodies.

## Code templates

A code template is a short word that stands for a piece of code. Type the word and press Tab to insert the code. You can
change the templates and add your own in **Tools > Options > Coding > Code Templates**.

## Inline completion

From 6.0.0 RC3 the editor can suggest code at the caret as grey text. Press Alt+\ to ask, Tab to accept, and Esc or keep
typing to drop it. **Tools > Options > Text Editor > General** turns it on or off, and can also ask when you stop typing;
that is off at first, because each request uses your quota.

The suggestions come from a source that an AddIn provides. A plain installation of 6.0.0 RC3 has none, so it shows no
suggestions. The IDE names the Chat AddIn, with the Codex command-line tool, as the source, but I did not find a published
version of the AddIn that includes it, and I have not seen a suggestion.

## Display options

**Tools > Options > Text Editor** has the pages for the editor:

- **General**: line numbers, the minimap, word wrap, folding, and the reference counts above types and members.
- **Markers and Rulers**: spaces, tabs, the current line and a column ruler.
- **Behavior**: tabs, indentation and the mouse wheel.

For fonts and colors, see [Fonts, colors and themes](appearance.md).
