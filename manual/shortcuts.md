# Keyboard shortcuts

From 6.0.1, you choose a key scheme in **Tools > Options > General > Keyboard**, in **Scheme**:

- **Visual Studio** is the default, also after an update. Its keys are in the first tables, from [Files](#files) on.
- **[SharpDevelop](#sharpdevelop)** has the keys of 6.0.0. Choose it to get them back.
- **[Rider](#rider)** has the keys of that program.

Shortcuts that you changed yourself stay. You can change any shortcut on the same page, and save your keys as a scheme of your own.

A comma means one key after the other, a semicolon separates two keys that do the same, and `/` separates the commands of a row.
A dash means that there is no key. Keyboards and desktops can take some keys: see [macOS](#macos), [Linux](#linux) and [Windows](#windows).

## Files {#files}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Create a file | **File > New > File** | Ctrl+N | Cmd+N |
| Create a solution | **File > New > Solution** | Ctrl+Shift+N | Cmd+Shift+N |
| Add a new item to a project | **Add > New Item** | Ctrl+Shift+A | Cmd+Shift+A |
| Add a file that exists to a project | **Add > Existing Item** | Alt+Shift+A | Cmd+Option+A |
| Open a file | **File > Open > File** | Ctrl+O | Cmd+O |
| Open a project or solution | **File > Open > Project/Solution** | Ctrl+Shift+O | Cmd+Shift+O |
| Save | **File > Save** | Ctrl+S | Cmd+S |
| Save all | **File > Save All** | Ctrl+Shift+S | Cmd+Shift+S |
| Close the file | **File > Close > File** | Ctrl+F4; Ctrl+W | Cmd+F4; Cmd+W |
| Close the solution | **File > Close > Solution** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Load the file from disk again | **File > Reload file** | – | – |
| Print | **File > Print** | Ctrl+P | Cmd+P |

## Editing {#editing}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Undo, redo | **Edit > Undo**, **Edit > Redo** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cut, copy, paste | **Edit > Cut**, **Copy**, **Paste** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Paste from the clipboard history | **Edit > Insert > Paste from clipboard ring** | Ctrl+Shift+V | Cmd+Shift+V |
| Insert a new GUID | **Edit > Insert > Insert new GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Select everything | **Edit > Select All** | Ctrl+A | Cmd+A |
| Delete the line | **Delete Line** | Ctrl+Shift+L | Cmd+Shift+L |
| Surround the selection with code | **Edit > Format > Surround with** | Ctrl+K, Ctrl+S | Cmd+K, Cmd+S |
| Comment out the selection | **Edit > Format > Comment region** | Ctrl+K, Ctrl+C; Ctrl+K, Ctrl+U; Ctrl+/ | Cmd+K, Cmd+C; Cmd+K, Cmd+U; Cmd+/ |
| Indent | **Edit > Format > Indent** | Ctrl+I | Cmd+I |
| Reformat | **Edit > Format > Reformat** | Ctrl+K, Ctrl+D; Ctrl+K, Ctrl+F | Cmd+K, Cmd+D; Cmd+K, Cmd+F |
| Remove and sort the usings | **Remove and Sort Usings** | Ctrl+R, Ctrl+G | Cmd+R, Cmd+G |
| Show quick fixes | The light bulb | Ctrl+.; Ctrl+T | Cmd+.; Cmd+T |
| Collapse or expand the block at the caret | **Edit > Folding > Toggle fold** | Ctrl+M, Ctrl+M | Cmd+Shift+M |
| Collapse or expand all blocks | **Edit > Folding > Toggle all folds** | Ctrl+M, Ctrl+L | Cmd+K, Cmd+0 |
| Collapse the method bodies | **Edit > Folding > Show definitions only** | Ctrl+M, Ctrl+O | Cmd+Shift+P |

## Search and navigation {#search-and-navigation}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Find | **Search > Find** | Ctrl+Shift+F | Cmd+Shift+F |
| Find the next match | **Search > Find Next** | F3 | F3 |
| Replace | **Search > Replace** | Ctrl+H; Ctrl+Shift+H | Cmd+Shift+H |
| Go to a line, type or file | **Search > Go To** | Ctrl+G; Ctrl+, | Cmd+G; Cmd+, |
| Go to the definition | **Search > Goto Definition** | F12 | F12 |
| Go to the definition of the type | **Go to Type Definition** | – | – |
| Find all uses | **Search > Find references** | Shift+F12 | Shift+F12 |
| Find the callers | **Find Callers** | Ctrl+K, Ctrl+T | Cmd+K, Cmd+T |
| Go to the implementation | **Search > Go to Implementation** | Ctrl+F12 | Cmd+F12 |
| Find derived symbols | **Search > Find derived symbols** | F6 | F6 |
| Find base symbols | **Search > Find base symbols** | Alt+Home | Option+Home |
| Go to the matching brace | **Search > Goto Matching Brace** | Ctrl+] | Cmd+] |
| Go back, go forward | **Navigate Back**, **Navigate Forward** | Ctrl+- / Ctrl+Shift+- | Cmd+- / Cmd+Shift+- |
| Rename a symbol | **Search > Rename** | Ctrl+R, Ctrl+R | Cmd+R, Cmd+R |
| Set or remove a bookmark | **Search > Toggle Bookmark** | Ctrl+K, Ctrl+K | Cmd+K, Cmd+K |
| Go to the next or previous bookmark | **Search > Next Bookmark**, **Prev Bookmark** | Ctrl+K, Ctrl+N / Ctrl+K, Ctrl+P | Cmd+K, Cmd+N / Cmd+K, Cmd+P |
| Remove all bookmarks | **Search > Clear All Bookmarks** | Ctrl+K, Ctrl+L | Cmd+K, Cmd+L |

## Building and debugging {#building-and-debugging}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Build the solution | **Build > Build Solution** | Ctrl+Shift+B | Cmd+Shift+B |
| Rebuild the solution | **Build > Rebuild Solution** | Alt+F8 | Option+F8 |
| Build or rebuild the selected project | The commands for the project in the **Build** menu | Ctrl+B / Alt+F9 | Cmd+B / Option+F9 |
| Stop a running build | **Build > Abort build** | Ctrl+Break; Pause | Cmd+Break; Pause |
| Run, or continue after a stop | **Debug > Run**, **Continue debugging** | F5 / F5 | F5 / F5 |
| Run without the debugger | **Debug > Run without debugger** | Ctrl+F5 | Option+F5 |
| Run the last build | **Debug > Run last build** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stop the program | **Debug > Stop process** | Shift+F5 | Shift+F5 |
| Pause the program | **Debug > Break** | Ctrl+Alt+Break | Cmd+Option+Break |
| Attach to a running program | **Debug > Attach to Process** | Ctrl+Alt+P | Cmd+Option+P |
| Apply code changes to the running program | **Apply Hot Reload Changes** | Alt+F10 | Option+F10 |
| Step over, into, out | **Debug > Step over**, **Step into**, **Step out** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Step into one call of the line | **Step Into Specific** | Shift+Alt+F11 | Shift+Option+F11 |
| Set or remove a breakpoint | **Debug > Toggle Breakpoint** | F9 | F9 |
| Run to the line of the caret while debugging (from 6.0.1) | **Run to cursor** | Ctrl+F10 | Cmd+F10 |
| Run to the line of the caret and ignore breakpoints | **Force Run to Cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Run the statement of another line next | **Set current statement** | Ctrl+Shift+F10 | Cmd+Shift+F10 |
| Go back to the line that runs next | **Show Next Statement** | Alt+Num * | Option+Num * |
| Look at a value while the program is stopped | **Quick Watch** | Shift+F9 | Shift+F9 |
| Send code to [C# or F# Interactive](interactive.md) | **Edit > Send To C# Interactive**, **Send To F# Interactive** | Alt+Enter | Option+Enter |
| Watch an expression | **Debug > Add watch expression** | Ctrl+F7 | Cmd+F7 |

From 6.0.1, Shift+F10 or the menu key opens the context menu in the **Projects** pad and in the debugger pads. In the editor, the menu opens
at the caret.

## Windows and pads {#windows-and-pads}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Show the Properties pad | **View > Properties** | F4 | F4 |
| Show the Projects pad | **View > Projects** | Ctrl+Alt+L | Cmd+Option+L |
| Show the Tools pad | **View > Tools** | Ctrl+Alt+X | Cmd+Option+X |
| Show the Output pad | **View > Output** | Ctrl+Alt+O | Cmd+Option+O |
| Show the Outline pad | **View > Outline** | Ctrl+Alt+T | Cmd+Option+T |
| Show the Error List | **View > Error List** | Ctrl+\\, Ctrl+E | Cmd+\\, Cmd+E |
| Show the Task List | **View > Task List** | Ctrl+\\, Ctrl+T | Cmd+\\, Cmd+T |
| Show the Search Results pad | **View > Tools > Search Results** | – | – |
| Show the Bookmarks pad | **View > Tools > Bookmarks** | Ctrl+K, Ctrl+W | Cmd+K, Cmd+W |
| Show the Unit Tests pad | **View > Tools > Unit Tests** | – | – |
| Show the Git Changes pad | **View > Git Changes** | Ctrl+0, Ctrl+G | Cmd+0, Cmd+G |
| Open the Git Workbench | **Git Workbench** | – | – |
| Show the debugger pads: Breakpoints, Callstack, Threads | **View > Debug** | Ctrl+Alt+B / Ctrl+Alt+C / Ctrl+Alt+H | Cmd+Option+B / Cmd+Option+C / – |
| Show the debugger pads: Loaded modules, Registers, Disassembly | **View > Debug** | Ctrl+Alt+U / Ctrl+Alt+G / Ctrl+Alt+D | Cmd+Option+U / Cmd+Option+G / – |
| Show the debugger pads: Processes, Console | **View > Debug** | Ctrl+Alt+Z / Ctrl+Alt+I | Cmd+Option+Z / Cmd+Option+I |
| Show the terminal | **View > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Start another terminal | **View > New Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Go to the next or previous tab | **Window > Next Window**, **Prev Window** | Ctrl+Tab; Ctrl+F6 / Ctrl+Shift+Tab; Ctrl+Shift+F6 | Control+Tab; Cmd+F6 / Control+Shift+Tab; Cmd+Shift+F6 |
| Keep a preview tab open | **Window > Keep Tab Open** | Ctrl+Alt+Home | Cmd+Option+Home |
| Full screen | **Fullscreen** | Alt+Shift+Enter | Option+Shift+Enter |
| Show the code of a Windows Forms design | **View Code** | F7 | F7 |
| Open the options | **Tools > Options** | – | – |
| Context help | **Help > Context help** | F1 | F1 |
| Help topics | **Help > Help Topics** | Alt+F1 | Option+F1 |

## SharpDevelop scheme {#sharpdevelop}

These are the keys of 6.0.0.

### Files {#sd-files}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Create a file | **File > New > File** | Ctrl+N | Cmd+N |
| Create a solution | **File > New > Solution** | Ctrl+Shift+N | Cmd+Shift+N |
| Open a file | **File > Open > File** | Ctrl+O | Cmd+O |
| Open a project or solution | **File > Open > Project/Solution** | Ctrl+Shift+O | Cmd+Shift+O |
| Save | **File > Save** | Ctrl+S | Cmd+S |
| Save all | **File > Save All** | Ctrl+Shift+S | Cmd+Shift+S |
| Close the file | **File > Close > File** | Ctrl+F4 | Cmd+F4 |
| Close the solution | **File > Close > Solution** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Load the file from disk again | **File > Reload file** | Ctrl+Shift+U | Cmd+Shift+U |
| Print | **File > Print** | Ctrl+P | Cmd+P |

### Editing {#sd-editing}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Undo, redo | **Edit > Undo**, **Edit > Redo** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cut, copy, paste | **Edit > Cut**, **Copy**, **Paste** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Paste from the clipboard history | **Edit > Insert > Paste from clipboard ring** | Ctrl+Shift+V | Cmd+Shift+V |
| Insert a new GUID | **Edit > Insert > Insert new GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Select everything | **Edit > Select All** | Ctrl+A | Cmd+A |
| Delete the line | **Delete Line** | Ctrl+D | Cmd+D |
| Surround the selection with code | **Edit > Format > Surround with** | Ctrl+J | Cmd+J |
| Comment out the selection | **Edit > Format > Comment region** | Ctrl+/ | Cmd+/ |
| Indent | **Edit > Format > Indent** | Ctrl+I | Cmd+I |
| Reformat | **Edit > Format > Reformat** | Ctrl+Shift+I | Cmd+Shift+I |
| Show quick fixes | The light bulb | Ctrl+T | Cmd+T |
| Collapse or expand the block at the caret | **Edit > Folding > Toggle fold** | Ctrl+Shift+M | Cmd+Shift+M |
| Collapse or expand all blocks | **Edit > Folding > Toggle all folds** | Ctrl+Shift+L | Cmd+Shift+L |
| Collapse the method bodies | **Edit > Folding > Show definitions only** | Ctrl+Shift+P | Cmd+Shift+P |

### Search and navigation {#sd-search-and-navigation}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Find | **Search > Find** | Ctrl+Shift+F | Cmd+Shift+F |
| Find the next match | **Search > Find Next** | F3 | F3 |
| Replace | **Search > Replace** | Ctrl+H | Control+H |
| Go to a line, type or file | **Search > Go To** | Ctrl+G | Cmd+G |
| Go to the definition | **Search > Goto Definition** | Ctrl+Enter | Cmd+Enter |
| Find all uses | **Search > Find references** | F12 | F12 |
| Go to the implementation | **Search > Go to Implementation** | Ctrl+F12 | Cmd+F12 |
| Find derived symbols | **Search > Find derived symbols** | F6 | F6 |
| Find base symbols | **Search > Find base symbols** | Shift+F6; Ctrl+F6 | Shift+F6; Cmd+F6 |
| Go to the matching brace | **Search > Goto Matching Brace** | Ctrl+B | Cmd+B |
| Rename a symbol | **Search > Rename** | Ctrl+R | Cmd+R |
| Set or remove a bookmark | **Search > Toggle Bookmark** | Ctrl+M | Control+M |
| Go to the next or previous bookmark | **Search > Next Bookmark**, **Prev Bookmark** | Ctrl+. / Ctrl+, | Cmd+. / Cmd+, |

### Building and debugging {#sd-building-and-debugging}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Build the solution | **Build > Build Solution** | F8 | F8 |
| Rebuild the solution | **Build > Rebuild Solution** | Alt+F8 | Option+F8 |
| Build or rebuild the selected project | The commands for the project in the **Build** menu | F9 / Alt+F9 | F9 / Option+F9 |
| Stop a running build | **Build > Abort build** | Pause | Pause |
| Run, or continue after a stop | **Debug > Run**, **Continue debugging** | F5 / F5 | F5 / F5 |
| Run without the debugger | **Debug > Run without debugger** | Ctrl+F5 | Control+F5 |
| Run the last build | **Debug > Run last build** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stop the program | **Debug > Stop process** | Shift+F5 | Shift+F5 |
| Step over, into, out | **Debug > Step over**, **Step into**, **Step out** | F10 / F11 / Shift+F11 | F10 / F11 / Shift+F11 |
| Step into one call of the line | **Step Into Specific** | Shift+Alt+F11 | Shift+Option+F11 |
| Set or remove a breakpoint | **Debug > Toggle Breakpoint** | F7 | F7 |
| Run to the line of the caret while debugging (from 6.0.1) | **Run to cursor** | Ctrl+F10 | Cmd+F10 |
| Run to the line of the caret and ignore breakpoints | **Force Run to Cursor** | Ctrl+Alt+F10 | Cmd+Option+F10 |
| Look at a value while the program is stopped | **Quick Watch** | Shift+F9 | Shift+F9 |
| Send code to [C# or F# Interactive](interactive.md) | **Edit > Send To C# Interactive**, **Send To F# Interactive** | Alt+Enter | Option+Enter |
| Watch an expression | **Debug > Add watch expression** | Ctrl+F7 | Cmd+F7 |

### Windows and pads {#sd-windows-and-pads}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Show the Properties pad | **View > Properties** | F4 | F4 |
| Show the terminal | **View > Terminal** | `` Ctrl+` `` | `` Control+` `` |
| Start another terminal | **View > New Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Go to the next or previous tab | **Window > Next Window**, **Prev Window** | Ctrl+Tab / Ctrl+Shift+Tab | Control+Tab / Control+Shift+Tab |
| Keep a preview tab open | **Window > Keep Tab Open** | Ctrl+Alt+Home | Cmd+Option+Home |
| Context help | **Help > Context help** | F1 | F1 |
| Help topics | **Help > Help Topics** | Alt+F1 | Option+F1 |

## Rider scheme {#rider}

Only the commands that have a key in this scheme are listed.

### Files {#rider-files}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Create a file | **File > New > File** | Ctrl+Alt+Insert | Cmd+Option+Insert |
| Open a file | **File > Open > File** | Ctrl+O | Cmd+O |
| Open a project or solution | **File > Open > Project/Solution** | Ctrl+Shift+O | Cmd+Shift+O |
| Save | **File > Save** | Ctrl+S | Cmd+S |
| Save all | **File > Save All** | Ctrl+Shift+S | Cmd+Shift+S |
| Close the file | **File > Close > File** | Ctrl+F4 | Cmd+F4 |
| Close the solution | **File > Close > Solution** | Ctrl+Shift+F4 | Cmd+Shift+F4 |
| Print | **File > Print** | Ctrl+P | Cmd+P |

### Editing {#rider-editing}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Undo, redo | **Edit > Undo**, **Edit > Redo** | Ctrl+Z / Ctrl+Y | Cmd+Z / Cmd+Y |
| Cut, copy, paste | **Edit > Cut**, **Copy**, **Paste** | Ctrl+X / Ctrl+C / Ctrl+V | Cmd+X / Cmd+C / Cmd+V |
| Paste from the clipboard history | **Edit > Insert > Paste from clipboard ring** | Ctrl+Shift+V | Cmd+Shift+V |
| Insert a new GUID | **Edit > Insert > Insert new GUID** | Ctrl+Shift+G | Cmd+Shift+G |
| Select everything | **Edit > Select All** | Ctrl+A | Cmd+A |
| Surround the selection with code | **Edit > Format > Surround with** | Ctrl+Alt+T | Cmd+Option+T |
| Comment out the selection | **Edit > Format > Comment region** | Ctrl+/ | Cmd+/ |
| Indent | **Edit > Format > Indent** | Ctrl+Alt+I | Cmd+Option+I |
| Reformat | **Edit > Format > Reformat** | Ctrl+Alt+L | Cmd+Option+L |
| Show quick fixes | The light bulb | Alt+Enter | Option+Enter |
| Collapse or expand the block at the caret | **Edit > Folding > Toggle fold** | Ctrl+. | Cmd+. |
| Collapse or expand all blocks | **Edit > Folding > Toggle all folds** | Ctrl+Shift+Num - | Cmd+Shift+Num - |
| Collapse the method bodies | **Edit > Folding > Show definitions only** | Ctrl+Shift+P | Cmd+Shift+P |

### Search and navigation {#rider-search-and-navigation}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Find | **Search > Find** | Ctrl+Shift+F | Cmd+Shift+F |
| Find the next match | **Search > Find Next** | F3 | F3 |
| Replace | **Search > Replace** | Ctrl+R; Ctrl+Shift+R | Cmd+R; Cmd+Shift+R |
| Go to a line, type or file | **Search > Go To** | Ctrl+G; Ctrl+N; Ctrl+Shift+N | Cmd+G; Cmd+N; Cmd+Shift+N |
| Go to the definition | **Search > Goto Definition** | Ctrl+B | Cmd+B |
| Go to the definition of the type | **Go to Type Definition** | Ctrl+Shift+B | Cmd+Shift+B |
| Find all uses | **Search > Find references** | Alt+F7 | Option+F7 |
| Go to the implementation | **Search > Go to Implementation** | Ctrl+Alt+B | Cmd+Option+B |
| Find derived symbols | **Search > Find derived symbols** | F6 | F6 |
| Find base symbols | **Search > Find base symbols** | Ctrl+U | Cmd+U |
| Go to the matching brace | **Search > Goto Matching Brace** | Ctrl+Shift+M | Cmd+Shift+M |
| Go back, go forward | **Navigate Back**, **Navigate Forward** | Ctrl+Alt+Left / Ctrl+Alt+Right | Cmd+Option+Left / Cmd+Option+Right |
| Rename a symbol | **Search > Rename** | Shift+F6 | Shift+F6 |
| Set or remove a bookmark | **Search > Toggle Bookmark** | F11 | F11 |

### Building and debugging {#rider-building-and-debugging}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Build the solution | **Build > Build Solution** | Ctrl+F9 | Cmd+F9 |
| Stop a running build | **Build > Abort build** | Pause | Pause |
| Run, or continue after a stop | **Debug > Run**, **Continue debugging** | Shift+F9 / F9 | Shift+F9 / F9 |
| Run without the debugger | **Debug > Run without debugger** | Shift+F10 | Shift+F10 |
| Run the last build | **Debug > Run last build** | Ctrl+Shift+F5 | Cmd+Shift+F5 |
| Stop the program | **Debug > Stop process** | Ctrl+F2 | Cmd+F2 |
| Attach to a running program | **Debug > Attach to Process** | Ctrl+Alt+F5 | – |
| Step over, into, out | **Debug > Step over**, **Step into**, **Step out** | F8 / F7 / Shift+F8 | F8 / F7 / Shift+F8 |
| Step into one call of the line | **Step Into Specific** | Shift+F7 | Shift+F7 |
| Set or remove a breakpoint | **Debug > Toggle Breakpoint** | Ctrl+F8 | Cmd+F8 |
| Run to the line of the caret while debugging (from 6.0.1) | **Run to cursor** | Alt+F9 | Option+F9 |
| Run to the line of the caret and ignore breakpoints | **Force Run to Cursor** | Ctrl+Alt+F9 | Cmd+Option+F9 |
| Look at a value while the program is stopped | **Quick Watch** | Alt+F8; Ctrl+Alt+F8 | Option+F8; Cmd+Option+F8 |
| Send code to [C# or F# Interactive](interactive.md) | **Edit > Send To C# Interactive**, **Send To F# Interactive** | Ctrl+\\ | Cmd+\\ |
| Watch an expression | **Debug > Add watch expression** | Ctrl+F7 | Cmd+F7 |

### Windows and pads {#rider-windows-and-pads}

| To do this | Command | Windows, Linux | macOS |
|---|---|---|---|
| Show the Properties pad | **View > Properties** | F4 | F4 |
| Show the Projects pad | **View > Projects** | Alt+1 | Cmd+1 |
| Show the Output pad | **View > Output** | Alt+4 | Cmd+4 |
| Show the Outline pad | **View > Outline** | Alt+7 | Cmd+7 |
| Show the Error List | **View > Error List** | Alt+6 | Cmd+6 |
| Show the Search Results pad | **View > Tools > Search Results** | Alt+3 | Cmd+3 |
| Show the Bookmarks pad | **View > Tools > Bookmarks** | Shift+F11 | Shift+F11 |
| Show the Unit Tests pad | **View > Tools > Unit Tests** | Alt+Shift+8 | Cmd+Shift+8 |
| Show the Git Changes pad | **View > Git Changes** | Alt+0 | Cmd+0 |
| Open the Git Workbench | **Git Workbench** | Alt+9 | Cmd+9 |
| Show the debugger pads: Breakpoints, Callstack, Threads | **View > Debug** | Ctrl+Shift+F8 / – / – | Cmd+Shift+F8 / – / – |
| Show the terminal | **View > Terminal** | Alt+F12 | Option+F12 |
| Start another terminal | **View > New Terminal** | `` Ctrl+Shift+` `` | `` Control+Shift+` `` |
| Go to the next or previous tab | **Window > Next Window**, **Prev Window** | Alt+Right; Ctrl+Tab / Alt+Left; Ctrl+Shift+Tab | Option+Right; Control+Tab / Option+Left; Control+Shift+Tab |
| Keep a preview tab open | **Window > Keep Tab Open** | Ctrl+Alt+Home | Cmd+Option+Home |
| Open the options | **Tools > Options** | Ctrl+Alt+S | Cmd+Option+S |
| Context help | **Help > Context help** | F1 | F1 |
| Help topics | **Help > Help Topics** | Alt+F1 | Option+F1 |

## macOS {#macos}

In the tables, the macOS column has the keys as a Mac names them. The Control key works where Command does, so a key that macOS
keeps for Command is written with Control.

- The F keys control the Mac until you hold Fn, or switch on **Use F1, F2, etc. keys as standard function keys** in the keyboard
  settings of macOS.
- macOS shows the desktop on F11. Change that key in the keyboard settings, or give the command another key.
- A Mac keyboard has no Pause or Break key.

## Linux {#linux}

Linux has the same keys as Windows. A desktop can take a key before OpenDevelop sees it. For example, on Ubuntu Ctrl+Alt+T opens a
terminal, Ctrl+Alt+L can lock the screen, Ctrl+Alt+F10 does not arrive, Ctrl+Alt+Left and Ctrl+Alt+Right can switch the
workspace, and Alt+F7, Alt+F8 and Alt+F10 move, resize and maximize windows. Give the command another key in
**Tools > Options > General > Keyboard**, or change the key of the desktop.

## Windows {#windows}

AltGr with a letter always types its character. For a shortcut with Ctrl+Alt, use the Alt key on the left.
