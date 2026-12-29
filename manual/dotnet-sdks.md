# The .NET runtime and the .NET SDK

OpenDevelop uses .NET in two separate roles. This page explains them, so that you know which install a problem comes from.
To choose an SDK, see [Installing OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Open a project you already have](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## The runtime runs the IDE {#the-runtime-runs-the-ide}

OpenDevelop is itself a .NET program. It needs the .NET 11 runtime, and it picks that runtime when it starts. This choice
only decides how the IDE runs. It does not decide how your projects are built.

## The SDK builds your projects {#the-sdk-builds-your-projects}

Restore, build, run, debug and test use the SDK selected in **Tools > Options > General > .NET SDK**. If you selected none,
OpenDevelop uses the SDK of the .NET install that it started with.

OpenDevelop does not go looking for another SDK when a build fails. If a project needs a newer SDK, select one in the options;
that is the only place where the choice is made. Environment variables such as `DOTNET_ROOT` do not override it either.

## Why the two are kept apart {#why-the-two-are-kept-apart}

One build uses one SDK from start to end. When parts of two installs are mixed in one build, MSBuild can fail with errors
that point nowhere near the cause, such as `MSB4018` or `MSB4216`. Keeping the build to the selected SDK avoids that, and
makes a build in OpenDevelop behave like `dotnet build` with the same SDK.
