# Azure Functions

The Azure Functions AddIn creates Azure Functions projects with the Azure Functions Core Tools (`func`), adds functions, runs
them on your computer and starts the Azurite storage emulator. Everything runs locally: you do not need an Azure account and
nothing is deployed to Azure.

> **New and preview.** The AddIn is in the [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) repository and
> is not in a release yet. Install it from the **AddIn Manager** once it is, as [Extra AddIns](extra-addins.md) describes.

## What you need first

- The [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), version 4. The
  AddIn creates projects for the isolated worker model with .NET 8, .NET 9 or .NET 10.
- A [.NET SDK](dotnet-sdks.md) for the framework you choose.
- To run timer, queue and blob functions, which need a storage connection, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite),
  for example from `npm install -g azurite`. HTTP functions do not need it.

## Tell OpenDevelop where the tools are

If `func` or Azurite is installed somewhere the AddIn does not look, choose it under **Tools > Options > Tools > Azure
Functions**. Each box shows what the automatic search finds; leave it empty to use that. A file you choose is used alone: if it
does not exist, the Azure Functions window says so.

## Create a project

1. Choose **Tools > Azure Functions...**. The status line shows which of `func`, the .NET SDK and Azurite were found.
2. Choose **New Project...**, pick the folder to create the project in, and answer the questions: the project name, the target
   framework and the trigger template of the first function.
3. Wait. A real `func init` and `func new` each took about 30 seconds on an Apple silicon Mac.
4. OpenDevelop then shows its **Open Solution** dialog. Open the new `.csproj`.

**New Function...** adds a function to the project of the open solution that has a `host.json`.

## Run it

Choose **Run (func start)**. It starts `func start` in the **Terminal** pad, in the project's folder, and needs a trusted
folder. The terminal lists the functions and their addresses; an HTTP function answers at
`http://localhost:7071/api/<name>`.

**Start Azurite** runs Azurite in the terminal with its data in OpenDevelop's local application data folder.
**Use Azurite Storage** sets `AzureWebJobsStorage` to `UseDevelopmentStorage=true` in the project's `local.settings.json`. A
project made by `func init` already has that value, so this is for projects that point somewhere else.

## What was tried

The window, the status line and the Options page were tried in OpenDevelop 6.0 on macOS with a stand-in for `func`. The same
commands the AddIn runs were tried by hand with Core Tools 4.17.0 and Azurite: a project for .NET 10 was created, with an HTTP,
a timer, a queue and a blob function, and `func start` with Azurite answered an HTTP request. **New Project...**,
**New Function...** and **Run** were not tried in the IDE with a real `func`. Windows and Linux were not tried.
