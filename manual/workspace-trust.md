# Why OpenDevelop asks whether you trust a folder

When you open a solution from a folder that is new to it, OpenDevelop asks whether you trust that folder. This page explains
why. How to answer is in [Your first project](first-project.md#open-a-project-you-already-have).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Opening a project can run its code {#opening-a-project-can-run-its-code}

A solution is more than text. Several things that an IDE does with it execute code that came with the solution:

| Work | Runs code from the folder because |
|---|---|
| Restore and build | MSBuild runs the targets and tasks that the project files name |
| Code analysis | Roslyn analyzers and source generators are loaded into the IDE |
| Run, debug and test | The program and its tests are started |
| Designers | The design view loads the project's assemblies and runs the constructors of its controls |
| Language services | Completion and errors need the references, which starts the language hosts |
| Terminal | A shell starts in the folder |

A folder from an unknown source can therefore do anything on your computer as soon as one of these starts.

## Restricted Mode {#restricted-mode}

If you do not trust the folder, OpenDevelop opens the solution in Restricted Mode. None of the work above runs: you can read
and edit the files, with the colors of the grammar only, and nothing is built or started.
The Terminal says so in the status bar.
**Restore Packages** and **Run without debugger** check the trust too.

A trust decision covers the folder and everything below it. OpenDevelop does not let you trust a whole drive or your user
folder, because that would cover far too much.
