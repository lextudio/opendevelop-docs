# AddIns

AddIns add features to OpenDevelop, such as a designer or a language. OpenDevelop comes with many. The **AddIn Manager** installs
more, and it can also update and remove them.

Open it with **Tools > AddIn Manager**.

![The AddIn Manager](images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## The lists {#the-lists}

The manager has three lists:

- **Installed** shows the AddIns that you installed. Select **Show preinstalled AddIns** to see those that come with
  OpenDevelop as well.
- **Available** shows AddIns that you can install.
- **Updates** shows newer versions of the AddIns you have.

Type in the **Search** box to narrow a list.

## Install an AddIn {#install-an-addin}

Select an AddIn in **Available** and choose **Install**. To install an AddIn from a file, choose **Install from archive** and
select its `.odaddin` or `.addin` file. When you open an `.odaddin` file with **File > Open > File**, OpenDevelop also asks whether to install it; I have not tried that. A change takes effect after you restart OpenDevelop. An AddIn is turned off with
**Disable** and removed with **Uninstall**.

## Where AddIns come from {#where-addins-come-from}

The manager lists the AddIns that are released on GitHub by repositories that you trust. OpenDevelop 6.0 trusts
`lextudio/opendevelop-addins` at the start. Add others in **Tools > Options > AddIns > Trusted repositories**, as
`owner/repository`. **Tools > Options > AddIns > General** has the option to check for updates automatically.

An AddIn runs inside OpenDevelop with all your rights, so it can do anything you can. Trust only repositories whose authors you
know.

An AddIn that does not support your system is refused when you install it, with a message that names the supported systems.

## AddIns from the opendevelop-addins repository {#addins-from-the-opendevelop-addins-repository}

The repository `lextudio/opendevelop-addins` publishes the AddIns that do not ship in the OpenDevelop package, such as an HTTP
client, a profiler, code coverage, C++ projects and the Workflow Designer. They are less stable and get less support than the AddIns that
come with OpenDevelop. [Extra AddIns (preview)](extra-addins.md) lists them and what was seen when they were tried.

## Write your own {#write-your-own}

See the [extensibility guide](../extensibility/README.md).
