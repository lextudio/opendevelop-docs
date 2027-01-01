# The Options window

**Tools > Options** opens the window with the settings of OpenDevelop. A tree on the left lists the pages, grouped into
categories, and the page you select is shown on the right. In this manual, **Tools > Options > Text Editor > General** means:
open the window, select **Text Editor**, then **General**.

Which pages you see depends on your system and on the [AddIns](addins.md) you have. **macOS Window**, for example, is only
there on macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Get to know OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## General {#general}

| Page | What it sets |
|---|---|
| **UI Language** | The language of the menus and windows. From 6.0.1, each language has its own name in the list. From 6.0.2, a [button in the menu row](installation.md#language-of-the-ide) has the same choice. |
| **Appearance** | The visual style, the status bar and toolbars, and where the document tabs are. |
| **IDE theme** | The light, dark or blue theme of the windows. See [Fonts, colors and themes](appearance.md). |
| **Keyboard** | The shortcuts, and from 6.0.1 the key scheme. See [Keyboard shortcuts](shortcuts.md). |
| **Projects and Solutions** | How projects are built. See [Building](building.md#build-options). |
| **.NET SDK** | The SDK that builds, debugs and tests your projects. See [Installing OpenDevelop](installation.md#choose-the-net-sdk). |
| **Load/Save** | Loading of user data, detecting changes made outside the IDE, the default file encoding, and whether deleted files go to the [recycle bin](projects.md#delete). |
| **Output Window** | The format, word wrap and font of the **Output** pad. |
| **Task list** | The comment tags that the **Task List** pad collects. |
| **Updates** | Checking for newer versions. See [Installing OpenDevelop](installation.md#updates). |

A new **UI Language** applies without a restart to the menu bar, the pad titles, the status bar, the
assembly browser and the **Chat** pad. I switched between English, Simplified Chinese and Japanese on macOS. A few texts
keep the old language until you restart, such as the Restricted Mode message already shown in the status bar and the total in the
**Unit Tests** pad.

**macOS Window** and **Terminal** are described in [Fonts, colors and themes](appearance.md). The category also has **Preview Features**.

## Coding {#coding}

**Code Generation**, **Edit Standard Headers** and **Code Templates**. The templates are described in
[Editing code](editor.md#code-templates).

## Text Editor {#text-editor}

**Code Completion**, **General**, **Markers and Rulers** and **Behavior** are described in [Editing code](editor.md#display-options).
**Syntax Theme** and **Highlighting** are described in [Fonts, colors and themes](appearance.md). The category also has
**Fonts and Colors**, **XML Options**, **XML Schemas** and **WPF Editor**.

## Tools {#tools}

**iOS Signing**, **Android Signing** and **Windows Signing** keep your teams, keys and certificates. See [Publish a program](publishing.md#signing) and
[Sign an iOS app](ios-apps.md#sign-the-app).

**External Tools** lists programs that you start from OpenDevelop. **Service References** sets the path of the tool that
creates service references. **Unit Tests** has the options of the [Unit Tests pad](unit-testing.md).

## Package Management {#package-management}

**General** and **Package Sources**. See [Building](building.md#packages).

## AddIns {#addins}

**General** and **Trusted repositories**. See [AddIns](addins.md).

## Debugging {#debugging}

**General** can apply Hot Reload changes each time you save; see [Debugging](debugging.md#change-code-while-it-runs). The category also has **Symbols**.

## Designers and version control {#designers-and-version-control}

**Windows Forms Designer** has the pages **General**, **Grid Options** and **Localization Model**. **Designer Canvas** has the
options of the WPF designer, and **Git AddIn** those of the Git commands. See [Visual designers](designers.md) and [Git](git.md).
