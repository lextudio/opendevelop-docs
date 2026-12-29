# Packaging and publishing

Extensions are published as `.odaddin` files on GitHub Releases. There is no registration and no central approval.

Extensions need OpenDevelop 6.0.0 or later, so say that in your README and release notes.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Publish an add-in](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Create the package {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

The result is `bin/odaddin/<project name>.odaddin`. The version is written to the manifest for you. It must be a
[Semantic Version](https://semver.org/) such as `1.2.3` or `1.2.3-rc.1`.

To test the package, choose **Install from archive...** in the AddIn Manager.

## Publish it {#publish-it}

Create a release in a **public** GitHub repository. Its tag is `v` followed by the version of the package:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- The tag and the version in the package must match. Otherwise OpenDevelop does not install it.
- Keep the file name the same in every release. OpenDevelop uses it to recognize the extension.
- One release can contain several extensions. They then share its version.
- Mark test versions as pre-releases. A final release of OpenDevelop shows them only when **Show prereleases** is
  ticked in the AddIn Manager.

## How users install it {#how-users-install-it}

Users add your repository, as `owner/repo`, under **Tools > Options > AddIns > Trusted repositories**. After that, the AddIn
Manager offers your extensions and their updates. Tell users why they can trust you, because an extension runs with all of
their rights, even in a process of its own.

## Other ways to publish {#other-ways-to-publish}

Useful extensions under the MIT License can be proposed for
[opendevelop-addins](https://github.com/lextudio/opendevelop-addins), which is trusted by default. Propose one with a
"New add-in proposal" issue in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Approval is
not guaranteed.
The [contribution guide of OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compares the
options.
