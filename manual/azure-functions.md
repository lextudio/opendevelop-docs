# Azure Functions

The Azure Functions AddIn creates Azure Functions projects with the Azure Functions Core Tools (`func`), adds functions, runs
them on your computer and starts the Azurite storage emulator. Everything runs locally: you do not need an Azure account and
nothing is deployed to Azure.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need first {#what-you-need-first}

- The [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), version 4. The
  AddIn creates projects for the isolated worker model with .NET 8, .NET 9 or .NET 10.
- A [.NET SDK](dotnet-sdks.md) for the framework you choose.
- To run timer, queue and blob functions, which need a storage connection, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite),
  for example from `npm install -g azurite`. HTTP functions do not need it.

## Tell OpenDevelop where the tools are {#tell-opendevelop-where-the-tools-are}

If `func` or Azurite is installed somewhere the AddIn does not look, choose it under **Tools > Options > Tools > Azure
Functions**. Each box shows what the automatic search finds; leave it empty to use that. A file you choose is used alone: if it
does not exist, the Azure Functions window says so.

## Create a project {#create-a-project}

1. Choose **Tools > Azure Functions...**. The status line shows which of `func`, the .NET SDK and Azurite were found.
2. Choose **New Project...** and fill in the form: the folder to create the project in (**Browse...** picks it), the project name,
   the target framework (`net8.0`, `net9.0` or `net10.0`) and the trigger template of the first function. Choose **OK**.
3. Wait. A real `func init` and `func new` each took about 30 seconds on an Apple silicon Mac. The line at the bottom of the
   window says "Created" with the project's folder when it is done.
4. Open the new `.csproj` with **File > Open > Solution**.

**New Function...** adds a function to the project of the open solution that has a `host.json`.

## Run it {#run-it}

Choose **Run (func start)**. It starts `func start` in the **Terminal** pad, in the project's folder, and needs a trusted
folder. The terminal lists the functions and their addresses; an HTTP function answers at
`http://localhost:7071/api/<name>`.

**Start Azurite** runs Azurite in the terminal with its data in OpenDevelop's local application data folder.
**Use Azurite Storage** sets `AzureWebJobsStorage` to `UseDevelopmentStorage=true` in the project's `local.settings.json`. A
project made by `func init` already has that value, so this is for projects that point somewhere else.

## What was tried {#what-was-tried}

The whole way was followed in OpenDevelop 6.0 on macOS with Core Tools 4.17.0 and the .NET 11 SDK, by a test that drives the
IDE: **New Project...** made a .NET 10 project with an HTTP function, the project was opened, **New Function...** added a timer
function, **Use Azurite Storage** kept the setting, and **Run (func start)** started the project in the terminal, where it
answered `http://localhost:7071/api/Function1` with "Welcome to Azure Functions!". It took about three and a half minutes.
A second run, with Azurite, made a project with a timer function, started Azurite with **Start Azurite**, and ran the project; the
host reported that it was running. A third run made a project with a queue function, put a message in its queue, ran the project,
and the function took the message from the queue. Without Azurite the same kind of project stops at startup with "Connection refused" on
port 10000. Other templates were tried only by hand outside the IDE, and Windows and Linux were not tried.
