# NuGet packages

A NuGet package is a library that you add to a project. OpenDevelop adds, updates and removes packages in the **Manage
Packages** window and writes the result into the project file.

These steps were tried on macOS with a Windows Forms project and the package source nuget.org.

## Add a package

1. Select the project in the **Projects** pad.
2. Choose **Project > Manage Packages...**. The window opens with the **Available** tab and a list of popular packages.
3. Type a name in the search box and press Enter, or choose a package from the list. The pane on the right shows details of
   the selected package, such as the author, the version, the license and the dependencies.
4. Press **Add** on the row of the package.

![The Manage Packages window with the Available tab](images/manage-packages.png)

OpenDevelop adds a line to the project file, for example:

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

The package is restored the next time you build. **Project > Restore Packages** downloads the packages that a project refers to
without building. Until then the **Installed** tab says "Not restored yet" for the package.

From 6.0.0 RC8, the next release candidate, **Restore Packages** uses the SDK that you chose in **Tools > Options > General > .NET SDK**. Before, it used
the `dotnet` that the system found first. It also no longer runs in [Restricted Mode](workspace-trust.md). I tried both on a development
build on macOS.

## Remove or update a package

The **Installed** tab lists the packages of the project. Press **Remove** on a row to take a package out; its line is removed from
the project file. The **Updates** tab lists the packages that have a newer version. It was empty in the test, so updating was
not tried.

The window has more tabs: **Recent**, **Dependencies**, **Consolidate** and **Central packages**. They were not tried.

## Package sources

The drop-down above the search box chooses where the search looks. The list is the one in **Tools > Options > Package
Management > Package Sources**. Tick **Include Prerelease** to see preview versions; this was not tried.

## The Package Manager Console

**View > Package Management Console** opens a tab of the **Terminal** pad named "Package Manager Console" with the name of
the project. It opened and showed an empty prompt. What it accepts was not tried.
