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

## Write your own

See the [extensibility guide](../extensibility/README.md).
