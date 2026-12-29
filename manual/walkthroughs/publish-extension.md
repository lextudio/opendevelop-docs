<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Publish an add-in

Pack your add-in, test the package, and let others install it from GitHub.

This is the walkthrough **Publish an add-in** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Open your add-in {#open}

Open the solution of an add-in that works. The walkthrough "Write a simple add-in" shows how to write one.

## 2. Pack it {#pack}

Right-click the project, choose Open in Terminal and enter this command:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

The folder bin/odaddin now has a file with the name of the project that ends in .odaddin.

Then mark this step as done.

## 3. Test the package {#test}

Open Tools > AddIn Manager, choose Install from archive and pick the file. Restart OpenDevelop and try your add-in as your users will.

Then mark this step as done.

## 4. Publish it on GitHub {#release}

Put the code into a public GitHub repository. Create a release there with the tag v1.0.0 and attach the file, on the website or with the GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

The tag must match the version of the package.

Then mark this step as done.

## 5. Tell others how to install it {#users}

Users enter your repository as owner/name in Tools > Options > AddIns > Trusted repositories. The AddIn Manager then offers your add-in and its updates. An add-in has all rights of its user, so say who you are.

Then mark this step as done.

## 6. Go on learning {#more}

The guide lists the rules for versions and the other ways to publish.

[Open the guide](../../extensibility/publishing.md)

## Read more {#read-more}

- [AddIns](../addins.md)
