# AddIns

AddIns add features to OpenDevelop, such as a designer or a language. OpenDevelop comes with many. The **AddIn Manager** installs
more, and it can also update and remove them.

Open it with **Tools > AddIn Manager**.

![The AddIn Manager](images/addin-manager.png)

## The lists

The manager has three lists:

- **Installed** shows the AddIns that you installed. Select **Show preinstalled AddIns** to see those that come with
  OpenDevelop as well.
- **Available** shows AddIns that you can install.
- **Updates** shows newer versions of the AddIns you have.

Type in the **Search** box to narrow a list.

## Install an AddIn

Select an AddIn in **Available** and choose **Install**. To install an AddIn from a file, choose **Install from archive** and
select its `.odaddin` or `.addin` file. A change takes effect after you restart OpenDevelop. An AddIn is turned off with
**Disable** and removed with **Uninstall**.

## Where AddIns come from

The manager lists the AddIns that are released on GitHub by repositories that you trust. No repository is trusted at the start.
Add one in **Tools > Options > AddIns > Trusted repositories**, as `owner/repository`. **Tools > Options > AddIns > General**
has the option to check for updates automatically.

An AddIn runs inside OpenDevelop with all your rights, so it can do anything you can. Trust only repositories whose authors you
know.

## AddIns from the opendevelop-addins repository

The repository `lextudio/opendevelop-addins` publishes the AddIns that do not ship in the OpenDevelop package. They are
attached to its GitHub releases as `.odaddin` files. To list them in the manager, add `lextudio/opendevelop-addins` as a
trusted repository. These AddIns are released with version 5.9.8 of that repository:

| AddIn | What it does | Platform |
|---|---|---|
| HexEditor | Shows and edits binary files as hex | All |
| ResourceEditor | Edits `.resx` and `.resources` files | All |
| SourceAnalysis | Runs StyleCop code analysis | All |
| AddinScout | Browses the loaded AddIn tree | All |
| CppBinding | C++ project support | Windows |
| FiletypeRegisterer | Registers OpenDevelop file types and icons | Windows |
| Reporting | Designs reports | All |
| Workflow Designer | Designs Windows Workflow Foundation (CoreWF) activities | All |
| MewUI Designer | Designs Aprillz.MewUI applications in C# | All |
| Stride Game Studio | Hosts the Stride asset and scene editors | Windows and macOS |

The table comes from the repository's own list. The AddIns were not installed for this page. The repository also builds
others that need OpenDevelop 6.0.0 or later and are not released yet, among them an HTTP client for `.http` files, a code
coverage view, a profiler and a WinUI and Uno designer. Their README files say what they do.

## Write your own

See the [extensibility guide](../extensibility/README.md).
