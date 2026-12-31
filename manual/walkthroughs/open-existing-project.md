<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Open a project you already have

Bring a solution or a folder from another editor, then build and run it.

This is the walkthrough **Open a project you already have** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open it {#open}

Choose a solution (.sln or .slnx) or a project file. OpenDevelop works with SDK-style projects: their first line names an Sdk. Older projects must be converted first.

Button in the IDE: **Open Project/Solution**

## 2. Decide whether you trust it {#trust}

Building a project can run code from its folder, so OpenDevelop asks first. Choose Trust Folder if you know where the code comes from. In Restricted Mode you can read and edit, but not build or run. Tools > Workspace Trust changes your decision. Then mark this step as done.

## 3. Build it {#build}

Press Ctrl+Shift+B. If something is wrong, the Error List pad lists it; double-click an entry to go to the place. If the .NET SDK is missing or the wrong one, choose another in Tools > Options > .NET SDK. Then mark this step as done.

## 4. Run it {#run}

If the solution has several programs, right-click the one to start in the Projects pad and choose Set as StartUp Project. Then press F5.

Button in the IDE: **Start Debugging**

## 5. Or open a folder {#folder}

File > Open > Open Folder opens a folder without a solution, as other editors do. The Projects pad shows its files, and a Node.js program or a web page in .vscode/launch.json can be started. Then mark this step as done.

## 6. Go on {#more}

The manual says more about solutions, folders and older projects.

[Open the manual](../projects.md)

## Read more {#read-more}

- [Your first project](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../workspace-trust.md)
- [The .NET runtime and the .NET SDK](../dotnet-sdks.md)
