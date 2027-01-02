# PowerShell

The PowerShell AddIn adds completion, checks, formatting, help, running and debugging for PowerShell scripts.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 or later (`pwsh`). The
AddIn includes PowerShell Editor Services, which gives the completion and checks. If `pwsh` is installed where OpenDevelop does
not find it, choose it in **Tools > Options > PowerShell**.

## Write a script {#write-a-script}

Open a `.ps1`, `.psm1` or `.psd1` file. You get completion, navigation and the findings of PSScriptAnalyzer in the
**Error List**. The right-click menu of the editor also has **Show PowerShell Help** and **Expand PowerShell Aliases**.

**Format Document** follows the style and the options in **Tools > Options > PowerShell**. The same page has the arguments of
your scripts and the settings file of PSScriptAnalyzer.

## Run and debug {#run-and-debug}

- **Debug > Run PowerShell Script** runs the script in the terminal.
- **F8** runs the selected lines.
- **Debug > Debug PowerShell Script** debugs it. The script runs in a PowerShell console in the terminal, where you can type
  commands while it is paused.

## Pester tests {#pester-tests}

In a file named `*.Tests.ps1`, **Run Pester Tests** runs the `Describe`, `Context` or `It` block at the caret, or the whole file.
**Debug Pester Tests** does the same in the debugger. Both need Pester 5 or later.

## What was tried {#what-was-tried}

The developers installed the AddIn with the AddIn Manager in OpenDevelop 6.0.2 on Ubuntu (ARM64) and saw completion in a `.ps1`
file with PowerShell installed. Debugging and Pester tests were not tried with this release. I have not tried this AddIn.
