# Writes manual/shortcuts.md: the keys of the three key schemes, for Windows and Linux and for macOS.
#   pwsh -File scripts/generate-shortcuts.ps1 [-Checkout ../OpenDevelop] [-Commit HEAD] [-Check] [-Output file]
# Visual Studio and Rider, and what is different on macOS, are read from KeyBindingSchemes.cs of the IDE. The keys of the
# SharpDevelop scheme are those of the menus of 6.0.0; they are written here, beside the text of each row.
# The translations of the page are kept in translations/xliff.
param([string]$Checkout = "$PSScriptRoot/../../OpenDevelop", [string]$Commit = 'HEAD', [switch]$Check, [string]$Output = "$PSScriptRoot/../manual/shortcuts.md")
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$code = (git -C $Checkout show "${Commit}:src/Main/ICSharpCode.Core.Presentation/KeyBindings/KeyBindingSchemes.cs") -join "`n"
$constants = @{}
foreach ($m in [regex]::Matches($code, 'const string (\w+) = "([^"]*)";')) { $constants[$m.Groups[1].Value] = $m.Groups[2].Value }
# the name of a command: what stands after the last dot, or after "pad:" and "editor:"
function Get-Name($prefix, $literal) { ((($constants[$prefix]) + $literal) -split '[.:]')[-1] }
function Read-Keys($start) {
    $at = $code.IndexOf($start)
    if ($at -lt 0) { throw "KeyBindingSchemes.cs has no $start" }
    $end = if ($start -like '*OnMac*') { '});' } else { '};' }; $block = $code.Substring($at, $code.IndexOf($end, $at) - $at)
    $keys = @{}
    foreach ($m in [regex]::Matches($block, '(?m)^\s*(?:\{\s*|\[)(\w+)?(?:\s*\+\s*)?(?:"([^"]+)")?(?:,\s*|\]\s*=\s*)"([^"]*)"')) {
        $name = Get-Name $m.Groups[1].Value $m.Groups[2].Value
        if ($keys.ContainsKey($name)) { throw "two commands are called $name" }
        $keys[$name] = $m.Groups[3].Value
    }
    $keys
}
$vs = Read-Keys 'Dictionary<string, string> visualStudio = new'
$rider = Read-Keys 'Dictionary<string, string> rider = new'
$vsMac = Read-Keys 'visualStudioOnMac = new'
$riderMac = Read-Keys 'riderOnMac = new'
if ($vs.Count -lt 40 -or $rider.Count -lt 40 -or $vsMac.Count -lt 3 -or $riderMac.Count -lt 1) { throw 'KeyBindingSchemes.cs was not read as expected' }

$sections = [ordered]@{
    'Files {#files}' = @(
        ,@('Create a file', '**File > New > File**', 'CreateNewFile=Ctrl+N')
        ,@('Create a solution', '**File > New > Solution**', 'CreateNewSolution=Ctrl+Shift+N')
        ,@('Add a new item to a project', '**Add > New Item**', 'NewItemProjectBrowserCommand=')
        ,@('Add a file that exists to a project', '**Add > Existing Item**', 'AddExistingFileProjectBrowserCommand=')
        ,@('Open a file', '**File > Open > File**', '=Ctrl+O')
        ,@('Open a project or solution', '**File > Open > Project/Solution**', '=Ctrl+Shift+O')
        ,@('Save', '**File > Save**', '=Ctrl+S')
        ,@('Save all', '**File > Save All**', '=Ctrl+Shift+S')
        ,@('Close the file', '**File > Close > File**', 'CloseFile=Ctrl+F4')
        ,@('Close the solution', '**File > Close > Solution**', '=Ctrl+Shift+F4')
        ,@('Load the file from disk again', '**File > Reload file**', 'ReloadFile=Ctrl+Shift+U')
        ,@('Print', '**File > Print**', '=Ctrl+P'))
    'Editing {#editing}' = @(
        ,@('Undo, redo', '**Edit > Undo**, **Edit > Redo**', '=Ctrl+Z', '=Ctrl+Y')
        ,@('Cut, copy, paste', '**Edit > Cut**, **Copy**, **Paste**', '=Ctrl+X', '=Ctrl+C', '=Ctrl+V')
        ,@('Paste from the clipboard history', '**Edit > Insert > Paste from clipboard ring**', '=Ctrl+Shift+V')
        ,@('Insert a new GUID', '**Edit > Insert > Insert new GUID**', '=Ctrl+Shift+G')
        ,@('Select everything', '**Edit > Select All**', '=Ctrl+A')
        ,@('Delete the line', '**Delete Line**', 'DeleteLine=Ctrl+D')
        ,@('Surround the selection with code', '**Edit > Format > Surround with**', 'SurroundWithCommand=Ctrl+J')
        ,@('Comment out the selection', '**Edit > Format > Comment region**', 'CommentRegion=Ctrl+OemQuestion')
        ,@('Indent', '**Edit > Format > Indent**', 'IndentSelection=Ctrl+I')
        ,@('Reformat', '**Edit > Format > Reformat**', 'ReformatSelection=Ctrl+Shift+I')
        ,@('Remove and sort the usings', '**Remove and Sort Usings**', 'OrganizeImports=')
        ,@('Show quick fixes', 'The light bulb', 'QuickActions=Ctrl+T')
        ,@('Collapse or expand the block at the caret', '**Edit > Folding > Toggle fold**', 'ToggleFolding=Ctrl+Shift+M')
        ,@('Collapse or expand all blocks', '**Edit > Folding > Toggle all folds**', 'ToggleAllFoldings=Ctrl+Shift+L')
        ,@('Collapse the method bodies', '**Edit > Folding > Show definitions only**', 'ShowDefinitionsOnly=Ctrl+Shift+P'))
    'Search and navigation {#search-and-navigation}' = @(
        ,@('Find', '**Search > Find**', '=Ctrl+Shift+F')
        ,@('Find the next match', '**Search > Find Next**', '=F3')
        ,@('Replace', '**Search > Replace**', 'Replace=Ctrl+H')
        ,@('Go to a line, type or file', '**Search > Go To**', 'GotoLineNumber=Ctrl+G')
        ,@('Go to the definition', '**Search > Goto Definition**', 'GoToDefinition=Ctrl+Return')
        ,@('Go to the definition of the type', '**Go to Type Definition**', 'GoToTypeDefinitionCommand=')
        ,@('Find all uses', '**Search > Find references**', 'FindReferencesCommand=F12')
        ,@('Find the callers', '**Find Callers**', 'FindCallersCommand=')
        ,@('Go to the implementation', '**Search > Go to Implementation**', 'GoToImplementationCommand=Ctrl+F12')
        ,@('Find derived symbols', '**Search > Find derived symbols**', '=F6')
        ,@('Find base symbols', '**Search > Find base symbols**', 'FindBaseClassesOrMembers=Shift+F6; Ctrl+F6')
        ,@('Go to the matching brace', '**Search > Goto Matching Brace**', 'GoToMatchingBrace=Ctrl+B')
        ,@('Go back, go forward', '**Navigate Back**, **Navigate Forward**', 'NavigateBack=', 'NavigateForward=')
        ,@('Rename a symbol', '**Search > Rename**', 'RenameSymbolCommand=Ctrl+R')
        ,@('Set or remove a bookmark', '**Search > Toggle Bookmark**', 'ToggleBookmark=Ctrl+M')
        ,@('Go to the next or previous bookmark', '**Search > Next Bookmark**, **Prev Bookmark**', 'NextBookmark=Ctrl+OemPeriod', 'PrevBookmark=Ctrl+OemComma')
        ,@('Remove all bookmarks', '**Search > Clear All Bookmarks**', 'ClearBookmarks='))
    'Building and debugging {#building-and-debugging}' = @(
        ,@('Build the solution', '**Build > Build Solution**', 'Build=F8')
        ,@('Rebuild the solution', '**Build > Rebuild Solution**', 'Rebuild=Alt+F8')
        ,@('Build or rebuild the selected project', 'The commands for the project in the **Build** menu', 'BuildProject=F9', 'RebuildProject=Alt+F9')
        ,@('Stop a running build', '**Build > Abort build**', 'AbortBuild=Pause')
        ,@('Run, or continue after a stop', '**Debug > Run**, **Continue debugging**', 'StartDebuggingCommand=F5', 'ContinueDebuggingCommand=F5')
        ,@('Run without the debugger', '**Debug > Run without debugger**', 'ExecuteWithoutDebugger=Ctrl+F5')
        ,@('Run the last build', '**Debug > Run last build**', '=Ctrl+Shift+F5')
        ,@('Stop the program', '**Debug > Stop process**', 'StopDebuggingCommand=Shift+F5')
        ,@('Pause the program', '**Debug > Break**', 'BreakDebuggingCommand=')
        ,@('Attach to a running program', '**Debug > Attach to Process**', 'AttachToProcessCommand=')
        ,@('Apply code changes to the running program', '**Apply Hot Reload Changes**', 'ApplyHotReloadCommand=')
        ,@('Step over, into, out', '**Debug > Step over**, **Step into**, **Step out**', 'StepDebuggingCommand=F10', 'StepIntoDebuggingCommand=F11', 'StepOutDebuggingCommand=Shift+F11')
        ,@('Step into one call of the line', '**Step Into Specific**', 'StepIntoSpecificCommand=Shift+Alt+F11')
        ,@('Set or remove a breakpoint', '**Debug > Toggle Breakpoint**', 'ToggleBreakpointCommand=F7')
        ,@('Run to the line of the caret while debugging (from 6.0.1)', '**Run to cursor**', 'RunToCursorCommand=Ctrl+F10')
        ,@('Run to the line of the caret and ignore breakpoints', '**Force Run to Cursor**', 'ForceRunToCursorCommand=Ctrl+Alt+F10')
        ,@('Run the statement of another line next', '**Set current statement**', 'SetCurrentStatementCommand=')
        ,@('Go back to the line that runs next', '**Show Next Statement**', 'ShowNextStatementCommand=')
        ,@('Look at a value while the program is stopped', '**Quick Watch**', 'QuickWatchCommand=Shift+F9')
        ,@('Send code to [C# or F# Interactive](interactive.md)', '**Edit > Send To C# Interactive**, **Send To F# Interactive**', 'SendToCSharpInteractiveCommand=Alt+Enter')
        ,@('Watch an expression', '**Debug > Add watch expression**', '=Ctrl+F7'))
    'Windows and pads {#windows-and-pads}' = @(
        ,@('Show the Properties pad', '**View > Properties**', '=F4')
        ,@('Show the Projects pad', '**View > Projects**', 'ProjectBrowser=')
        ,@('Show the Tools pad', '**View > Tools**', 'SideBar=')
        ,@('Show the Output pad', '**View > Output**', 'OutputPad=')
        ,@('Show the Outline pad', '**View > Outline**', 'OutlinePad=')
        ,@('Show the Error List', '**View > Error List**', 'ErrorList=')
        ,@('Show the Task List', '**View > Task List**', 'TaskList=')
        ,@('Show the Search Results pad', '**View > Tools > Search Results**', 'SearchResults=')
        ,@('Show the Bookmarks pad', '**View > Tools > Bookmarks**', 'Bookmarks=')
        ,@('Show the Unit Tests pad', '**View > Tools > Unit Tests**', 'UnitTestsPad=')
        ,@('Show the Git Changes pad', '**View > Git Changes**', 'ChangesToolWindow=')
        ,@('Open the Git Workbench', '**Git Workbench**', 'ShowGitWorkbenchCommand=')
        ,@('Show the debugger pads: Breakpoints, Callstack, Threads', '**View > Debug**', 'BreakPointsPad=', 'CallStackPad=', 'ThreadsPad=')
        ,@('Show the debugger pads: Loaded modules, Registers, Disassembly', '**View > Debug**', 'LoadedModulesPad=', 'RegistersPad=', 'DisassemblyPad=')
        ,@('Show the debugger pads: Processes, Console', '**View > Debug**', 'ProcessesPad=', 'ConsolePad=')
        ,@('Show the terminal', '**View > Terminal**', 'ShowTerminalCommand=Ctrl+OemTilde')
        ,@('Start another terminal', '**View > New Terminal**', '=Ctrl+Shift+OemTilde')
        ,@('Go to the next or previous tab', '**Window > Next Window**, **Prev Window**', 'SelectNextWindow=Ctrl+Tab', 'SelectPrevWindow=Ctrl+Shift+Tab')
        ,@('Keep a preview tab open', '**Window > Keep Tab Open**', '=Ctrl+Alt+Home')
        ,@('Full screen', '**Fullscreen**', 'ToggleFullscreenCommand=')
        ,@('Show the code of a Windows Forms design', '**View Code**', 'ViewCode=')
        ,@('Open the options', '**Tools > Options**', 'OptionsCommand=')
        ,@('Context help', '**Help > Context help**', '=F1')
        ,@('Help topics', '**Help > Help Topics**', '=Alt+F1'))
}
function Format-Key([string]$keys, [switch]$Mac) {
    if (-not $keys) { return '–' }
    $strokes = foreach ($choice in $keys -split '; ') {
        $parts = foreach ($stroke in $choice -split ', ') {
            $s = $stroke -replace 'OemPeriod', '.' -replace 'OemComma', ',' -replace 'OemQuestion', '/' -replace 'OemPipe', '\' -replace 'OemCloseBrackets', ']' `
                -replace 'OemMinus', '-' -replace 'OemTilde', '`' -replace 'Cancel', 'Break' -replace '\bD(\d)\b', '$1' -replace 'Return', 'Enter' -replace 'Multiply', 'Num *' -replace 'Subtract', 'Num -'
            if ($Mac) {
                $s = $s -replace '\bCtrl\b', 'Cmd' -replace '\bAlt\b', 'Option'
                # macOS takes these with Command; the Control key works in the IDE too
                if ($s -match '^Cmd\+(H|M|F5)$' -or $s -match '^Cmd\+(Shift\+)?(Tab|`)$') { $s = $s -replace '^Cmd', 'Control' }
            }
            $s
        }
        $parts -join ', '
    }
    $text = $strokes -join '; '
    if ($text.Contains('`')) { return (($strokes | ForEach-Object { '`` ' + $_ + ' ``' }) -join '; ') }
    $text.Replace('\', '\\')
}
$used = @{}
function Get-Cell($specs, $scheme, [switch]$Mac) {
    $cells = foreach ($s in $specs) {
        $name, $key = $s -split '=', 2
        if ($name) {
            $used[$name] = $true
            $own = @{ vs = $vs; rider = $rider }[$scheme]
            if ($own -and $own.ContainsKey($name)) { $key = $own[$name] }
            $mine = @{ vs = $vsMac; rider = $riderMac }[$scheme]
            if ($Mac -and $mine -and $mine.ContainsKey($name)) { $key = $mine[$name] }
        }
        Format-Key $key -Mac:$Mac
    }
    $cells -join ' / '
}
$out = [Collections.Generic.List[string]]::new()
function Add-Text($text) { $out.AddRange([string[]](($text -replace "`r", '') -split "`n")) }
function Add-Table($rows, $scheme, [switch]$SkipEmpty) {
    $out.Add('| To do this | Command | Windows, Linux | macOS |'); $out.Add('|---|---|---|---|')
    foreach ($row in $rows) {
        $specs = $row[2..($row.Count - 1)]
        $keys = Get-Cell $specs $scheme
        if ($SkipEmpty -and $keys -match '^–( / –)*$') { continue }
        $out.Add("| $($row[0]) | $($row[1]) | $keys | $(Get-Cell $specs $scheme -Mac) |")
    }
}
Add-Text @'
# Keyboard shortcuts

From 6.0.1, you choose a key scheme in **Tools > Options > General > Keyboard**, in **Scheme**:

- **Visual Studio** is the default, also after an update. Its keys are in the first tables, from [Files](#files) on.
- **[SharpDevelop](#sharpdevelop)** has the keys of 6.0.0. Choose it to get them back.
- **[Rider](#rider)** has the keys of that program.

Shortcuts that you changed yourself stay. You can change any shortcut on the same page, and save your keys as a scheme of your own.

A comma means one key after the other, a semicolon separates two keys that do the same, and `/` separates the commands of a row.
A dash means that there is no key. Keyboards and desktops can take some keys: see [macOS](#macos), [Linux](#linux) and [Windows](#windows).
'@
foreach ($title in $sections.Keys) {
    $out.Add(''); $out.Add("## $title"); $out.Add('')
    Add-Table $sections[$title] 'vs'
    if ($title -like 'Building*') {
        $out.Add(''); Add-Text "From 6.0.1, Shift+F10 or the menu key opens the context menu in the **Projects** pad and in the debugger pads. In the editor, the menu opens`nat the caret."
    }
}
foreach ($scheme in @(@('SharpDevelop scheme {#sharpdevelop}', 'sd', 'These are the keys of 6.0.0.'), @('Rider scheme {#rider}', 'rider', 'Only the commands that have a key in this scheme are listed.'))) {
    $out.Add(''); $out.Add("## $($scheme[0])"); $out.Add(''); $out.Add($scheme[2])
    foreach ($title in $sections.Keys) {
        $id = $scheme[1] + '-' + [regex]::Match($title, '\{#([^}]+)\}').Groups[1].Value
        $out.Add(''); $out.Add("### $($title -replace ' \{#.*', '') {#$id}"); $out.Add('')
        Add-Table $sections[$title] $scheme[1] -SkipEmpty
    }
}
Add-Text @'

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
'@
$text = ($out -join "`n") + "`n"
$left = @($vs.Keys + $rider.Keys | Sort-Object -Unique | Where-Object { -not $used.ContainsKey($_) -and $_ -ne 'SendToFSharpInteractiveCommand' })
if ($left) { throw "commands with a key of their own that the page does not list: $($left -join ', ')" }
if ($Check) { if ([IO.File]::ReadAllText($Output) -ne $text) { 'manual/shortcuts.md is out of date'; exit 1 }; 'manual/shortcuts.md is up to date' }
else { [IO.File]::WriteAllText($Output, $text); "written: $Output" }
