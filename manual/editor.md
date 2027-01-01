# Editing code

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Read and improve code](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Completion {#completion}

In C# and Visual Basic files, and in other languages that have language support, a list of suggestions opens while you type.
Keep typing to narrow it, use the arrow keys to move, and press Tab or Enter to insert the selected entry.

![The list of suggestions after typing plants. in a C# file](images/completion.png)

- Ctrl+Space opens the list yourself.
- Ctrl+Shift+Space shows the parameters of the method you are calling.

**Tools > Options > Text Editor > Code Completion** decides when the list opens and which keys insert an entry.

The list also tells you more, as in the picture:

- Beside a name you see its parameters, and at the end of the row its type or namespace. The letters that you typed are bold, and an obsolete member is struck out.
- The buttons below the list show only some kinds of entries, such as methods or types. Point at a button to see its kind.
- **Not imported** shows or hides the entries whose namespace your file does not use yet. OpenDevelop remembers this choice.
- A key such as `.` or `(` inserts the entry only where the language allows it. Where you type a new name, such as the parameter of a lambda, only Tab and Enter insert one.
- In languages with a language server, Tab can replace the whole word at the caret, if the server supports it.

How much you see depends on the language. The picture is from Windows. I have not tried the buttons and the keys yet.

## Hints while you read {#hints-while-you-read}

The editor shows more of what the language knows. This works in C# and in any language whose language server
offers it.

![C# code with inlay hints, a highlighted symbol and fold markers in the gutter](images/editor-language.png)

- **Inlay hints** are small gray texts in the line. They name the parameter that a value goes to (`scale:`, `label:`) and the
  type that `var` stands for (`: double`). They are in the picture above.
- **Highlighted occurrences**: put the caret on a symbol and its other uses in the file get a background.
- **Parameter help** opens when you type a comma in a call, and the parameter you are on is bold. The release notes say that
  it opens on `(` and with Ctrl+Shift+Space too, and that it lists the overloads of a method.

  ![Parameter help for Square.Area, with the second parameter in bold](images/parameter-help.png)

- **Folding** follows the structure of the code, see [Folding](#folding).

Inlay hints can be turned off in **Tools > Options > Text Editor > Markers and Rulers**, with **Show inline parameter and type
hints**. **Highlight symbols** on the same page turns the occurrences off.

## Light bulb {#light-bulb}

When OpenDevelop can fix or improve the code at the caret, it shows a light bulb. Click it to see the suggestions. They come
from Roslyn and from the analyzers of your project.

## Moving around {#moving-around}

| Go to | Command | Shortcut |
|---|---|---|
| A line, a type or a file | **Search > Go To** | Ctrl+G |
| The definition of a symbol | **Search > Goto Definition** | F12, or Ctrl+click |
| The implementation of an interface member | **Search > Go to Implementation** | Ctrl+F12 |
| The type of a variable or member | **Search > Go to Type Definition** | |
| All uses of a symbol | **Search > Find References** | Shift+F12 |
| The places that call a method | **Search > Find Callers** | |
| The methods that a method calls | **Search > Find Called Functions** | |
| Derived types and overrides | **Search > Find derived symbols** | F6 |
| Base types and members | **Search > Find base symbols** | Alt+Home |
| The matching brace | **Search > Goto Matching Brace** | Ctrl+] |
| The next tab | **Window > Next Window** | Ctrl+Tab |

**Search > Go To** (Ctrl+G) also lists the symbols of the solution, such as types and methods, a moment after you type. The
callers and the called methods are shown in the **Search Results** pad. Go to Implementation and Go to Type Definition jump
to the place. What they do when there are several places was not tried.

In a large solution, **Find References** can take a minute or more. The status bar shows that it runs, and the **Cancel** button there ends it.

### How often something is used {#openlens}

In C# and Visual Basic, a line above each type and member says how often it is used, such as "3 references". This is OpenLens. Click it for the list of the places.
A count ends at "99+ references", as in Visual Studio. The list still has all of them, but in a large solution it can take a minute or more to
open; the status bar shows that the search runs.

A bookmark marks a line that you want to come back to. Ctrl+K, Ctrl+K sets or removes one, and Ctrl+K, Ctrl+N and Ctrl+K, Ctrl+P go to the next and
the previous one. The **Bookmarks** pad lists them all.

## Drag and drop {#drag-and-drop}

You can use the mouse between OpenDevelop and other programs:

- Drop a file on the editor to open it.
- Drag selected text to another program, or text from another program into the editor. Escape cancels the drag.

This was tried on Windows, and so was copying text to Notepad and back. I did not try it on macOS and Linux.

## Insert and overwrite {#insert-and-overwrite}

The status bar shows **INS** while typing inserts text, and **OVR** while it overwrites the text after the caret. The Insert key
switches between the two, as in Visual Studio. Mac keyboards have no Insert key. I have not tried this yet.

## Find and replace {#find-and-replace}

**Search > Find** (Ctrl+Shift+F) and **Search > Replace** (Ctrl+H) search the selection, the current document, all open
documents, the project or the solution. They accept plain text, wildcards and regular expressions. **Find all**
lists every match in the **Search Results** pad. F3 goes to the next match.

## Rename {#rename}

Put the caret on a symbol and choose **Search > Rename**, or press Ctrl+R, Ctrl+R. This changes the symbol everywhere in the
solution, unlike find and replace, which only compares text.

From OpenDevelop 6.0.2, you type the new name in a box over the old one in the editor. Below the box are the choices **Rename overloads** (shown for members, such as methods), **Include comments** and **Include strings**; they are off at first. Press Enter to rename. Press Escape, or click somewhere else, to cancel. If a name cannot be used, the box turns red, shows the reason and stays open. Earlier versions ask for the new name in a dialog. A name from .NET or from a package, such as `Console`, cannot be renamed, and the status bar says so.

## Formatting {#formatting}

The **Edit > Format** menu indents, reformats and comments out code, changes case, sorts lines, and converts between tabs and
spaces. The context menu of the editor also has commands to comment out, indent and reformat the code.

**Reformat** (Ctrl+K, Ctrl+D) also works in project files and other XML files. It formats the selection, or
the whole file if nothing is selected. It changes only the white space between the markup. A file that is not well-formed
XML stays as it is, and the Errors pad says why. I tried the whole-file case from the context menu in an `.xml` file, on
macOS with Apple silicon, but not a selection, a project file or the shortcut.

The editor can do this when you save. In **Tools > Options > Text Editor > Behavior**, under **Saving**,
choose **Format the document on Save and Save All**. The option beside it removes and sorts `using` directives on save.
Both are off at first. I tried formatting with **File > Save** on a C# file; I did not try the `using` option.

### EditorConfig {#editorconfig}

If the folder of a file, or one above it, has an `.editorconfig` file, the editor takes these settings from it:

- the indentation style, the indentation size and the tab width;
- `insert_final_newline` and `trim_trailing_whitespace`, when you save.

A setting in the file wins over the same setting in **Tools > Options**. After you change an `.editorconfig` file, choose
**Edit > Format > EditorConfig: Reload**. **Edit > Format > EditorConfig: Show Effective Settings** shows what applies to the
open file.

## Large files {#large-files}

A file over 3,000,000 characters opens with a **Large File** notice. According to the notice, syntax
coloring, search, editing and completion with Ctrl+Space still work, while semantic coloring, live diagnostics, OpenLens,
inlay hints, folding and completion while you type are off for that file. I checked only that the notice appears and that
the file has syntax coloring.

## Large solutions {#large-solutions}

After you open a solution with many projects, errors and reference counts take a while to appear, above all on a slow computer. Completion does not wait for them:
OpenDevelop stops counting while it makes the list. The developers tried this with the solution of OpenDevelop itself on Ubuntu, on a computer with four processors:
the completion list came after one to two seconds while the counting went on, and errors came and went within 20 seconds.

## Typing Chinese, Japanese or Korean {#typing-chinese-japanese-or-korean}

Text that you compose with an input method on macOS or Linux is underlined until you accept it. One **Undo** then removes the whole text. I did not try this.

## Unsaved files {#unsaved-files}

OpenDevelop asks about every changed file when you close it, also about one that belongs to no open solution. I tried it
with two text files, through the IDE's automation on macOS: cancelling kept the IDE open, and saving wrote both files.

OpenDevelop also copies unsaved text every few seconds. After a crash or a power failure, the next start offers to restore it.
From OpenDevelop 6.0.2, **Restore** also opens the solution or folder again, and then puts the text into its files.

## Folding {#folding}

Click the marker at the left of a block to collapse it. Ctrl+M, Ctrl+M does the same for the block at the caret, and
Ctrl+M, Ctrl+L for all blocks. **Edit > Folding > Show definitions only** collapses the method bodies.

## Code templates {#code-templates}

A code template is a short word that stands for a piece of code. Type the word and press Tab to insert the code. You can
change the templates and add your own in **Tools > Options > Coding > Code Templates**.

## Display options {#display-options}

**Tools > Options > Text Editor** has the pages for the editor:

- **General**: line numbers, the minimap, word wrap, folding, and the reference counts above types and members. The minimap
  shows the whole file at the right edge, between the text and the vertical scroll bar. It is off by default.
- **Markers and Rulers**: spaces, tabs, the current line, a column ruler, highlighted symbols and inlay hints.
- **Behavior**: tabs, indentation and the mouse wheel.

For fonts and colors, see [Fonts, colors and themes](appearance.md).

## What was tried {#what-was-tried}

In a test version of 6.0.0 on macOS with Apple silicon, through the IDE's automation. The checks are in `tests/check-features.py`.

In a C# console project:

- the three inlay hints in the picture above, the highlighted uses of `area`, and the folding of the two classes and of `Main`;
- parameter help after typing a comma (`double Square.Area(int scale, string label)`, with `string label` as the active
  parameter), and after typing `(` in a call of a method with two overloads, which listed both;
- the symbol `Square` in **Go To**;
- **Go to Implementation** from `IShape.Area` to `Square.Area`, **Go to Type Definition** from a variable to its class, and
  **Find Callers** (one place found);
- **Find Called Functions** on `Main`: two places found, `Calc.Add` and the constructor of `Calc`; `Console.WriteLine` was not
  listed;
- the minimap was off at the start and showed after I turned it on.

In a Visual Basic console project: completion after `name.` listed 122 entries, including `Chars`; the hover on `name` said
`(local variable) name As String`; the light bulb offered 7 actions on a line, such as **Extract method**; and the build error
`'Len' is not a member of 'String'` was also marked in the editor. No inlay hints or highlighted uses appeared in Visual Basic.

With the HTML language server (`vscode-langservers-extracted`, see [HTML IntelliSense](html-intellisense.md)): the links
`other.html` and `x.png` were found, folding worked, both tags of an element were highlighted, the hover on `div` described the
element, **Format Document** indented with tabs, and the completion list opened after typing `<`. The server offered no quick
fixes: the IDE answered that it does not handle code actions.

Not tried: Ctrl+Shift+Space, turning the inlay hints and the highlights off, other language servers, Windows and Linux. The
automation has no way to press that shortcut or to change those options, and I did not click through the windows by hand. The
light bulb has no frame.
