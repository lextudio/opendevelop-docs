# NuGet packages

A NuGet package is a library that you add to a project. OpenDevelop adds, updates and removes packages in the **Manage
Packages** window and writes the result into the project file.

These steps were tried on macOS with a Windows Forms project and the package source nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Use a NuGet package](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Add a package {#add-a-package}

1. Select the project in the **Projects** pad.
2. Choose **Project > Manage Packages...**. The window opens with the **Available** tab and a list of popular packages.
3. Type a name in the search box and press Enter, or choose a package from the list. The pane on the right shows details of
   the selected package, such as the author, the version, the license and the dependencies.
4. Press **Add** on the row of the package.

![The Manage Packages window with the Available tab](images/manage-packages.png)

OpenDevelop adds a line to the project file, for example:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

The package is restored the next time you build. **Project > Restore Packages** downloads the packages that a project refers to
without building. Until then the **Installed** tab says "Not restored yet" for the package.

**Restore Packages** uses the SDK that you chose in **Tools > Options > General > .NET SDK**. It does
not run in [Restricted Mode](workspace-trust.md). I tried both on macOS.

## Remove or update a package {#remove-or-update-a-package}

The **Installed** tab lists the packages of the project. Press **Remove** on a row to take a package out; its line is removed from
the project file. The **Updates** tab lists the packages that have a newer version. It was empty in the test, so updating was
not tried.

The window has more tabs: **Recent**, **Dependencies**, **Consolidate** and **Central packages**. They were not tried.

## Packages of the whole solution {#solution-packages}

From 6.0.1, **Manage Packages** also works on all projects together. Select the solution in the **Projects** pad, right-click it and choose
**Manage Packages...**. It works on the SDK-style projects. A solution with one project counts as that project.

- **Installed** has one row for each package, with the highest version that a project uses. The details list the projects and their versions.
- **Updates** lists a package as soon as one project is behind. **Update All** updates every project that is behind.
- **Manage** on a row lists the projects, each with a check box. In **Installed** and **Available**, a tick means that the project has the
  package: tick it to install the package, clear it to remove it. A project that has the package keeps its version. To change the version,
  use **Updates** or **Consolidate**. In **Updates**, you can tick only projects that have an older version.

If your solution keeps its versions in `Directory.Packages.props`, an update changes the shared version. It then also counts for projects that
you did not tick, and they are restored with their next build. A project with `VersionOverride` changes only its own version. These versions
also show in the package manager, the **Projects** pad and the **Properties** pad.

A project with several `PackageReference` entries for one package, for example one for each target framework, is not updated. The message says
to edit the project file. `packages.config` is not supported here.

## While an operation runs {#package-operations}

From 6.0.1, the line at the bottom of the window says what is happening, with a progress bar above it. It names each change and its number, such
as **Updating Serilog to 4.4.2 in Lib (2 of 4)**. All projects are changed first and then restored together. During the restore, the line shows
the time and the last line of the output.

Press **Cancel** beside the line, or Escape, to stop. What is restored by then stays, and the rest goes back. Closing the window does not cancel.

If a project cannot be restored, its file goes back to what it was before, as in Visual Studio. The other projects stay changed. In
`Directory.Packages.props`, the versions that the failed project uses go back, for all projects. OpenDevelop does not overwrite a file that
has other changes, and the message says so.

## Package sources {#package-sources}

The drop-down above the search box chooses where the search looks. The list is the one in **Tools > Options > Package
Management > Package Sources**. Tick **Include Prerelease** to see preview versions; this was not tried.

## The check of signatures {#signatures}

NuGet checks the signature of a package before it installs it. When this check fails on your computer although the package is good, you can turn it off, on macOS and Linux:
tick **Do not check the signatures of NuGet packages** in **Tools > Options > Package Management > General**. Without the check, nobody notices a forged or changed package, so
leave it on unless you need this. On Windows, NuGet always checks. I did not try this option.

## The Package Manager Console {#the-package-manager-console}

**View > Package Management Console** opens a tab of the **Terminal** pad named "Package Manager Console" with the name of
the project. It opened and showed an empty prompt. What it accepts was not tried.
