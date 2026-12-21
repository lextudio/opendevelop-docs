# OpenAvalon

[OpenAvalon](/openavalon/) is an open-source .NET UI framework developed by LeXtudio. It brings a familiar WPF
programming model to desktop, mobile and browser targets. OpenDevelop uses OpenAvalon, and other applications can use it
independently. Packages are preview releases, and compatibility depends on the application and platform.

OpenAvalon builds on Microsoft's WPF and on work in LibreWPF, LibreWinForms and ProGPU. We are grateful to their
maintainers and contributors for that foundation.

## OpenAvalon and the upstream packages {#openavalon-or-the-packages-on-nugetorg}

OpenAvalon is independently developed and distributed under the `OpenAvalon.*` package names on nuget.org.
LibreWPF and LibreWinForms packages on nuget.org are separate releases. Choose the package family that matches your
project, and follow that project's installation and compatibility guidance. OpenDevelop uses OpenAvalon packages.

## How text is drawn

On portable platforms OpenAvalon's graphics stack draws text using the available platform and rendering paths. Font
availability and input methods vary by platform. See [Fonts, colors and themes](/manual/appearance#editor-font) for
OpenDevelop's text settings.

## Features that are not in the main projects

OpenAvalon develops several capabilities alongside its desktop framework:

- **XAML source generator:** compile XAML to code, with typed binding paths where a data type is supplied.
- **NativeAOT:** use compiled XAML with native publishing for supported application paths. Verify your own dependencies
  and platform; not every WPF feature is compatible with trimming or AOT.
- **F#:** use generated XAML with F# projects.
- **Mobile and browser:** use the SDK's iOS, Android and browser heads to run a shared application. Browser rendering
  uses WebGPU; device, browser and workload requirements vary.
- **Accessibility:** platform bridges connect WPF automation peers to native accessibility APIs; coverage differs by
  platform and should be tested with the assistive technology your application supports.

For current samples and their tested configurations, see the
[OpenAvalon repository](https://github.com/lextudio/openavalon/tree/main/samples).

## Get the packages

[Use the OpenAvalon packages](use-openavalon.md) explains the package source, SDK version and XAML source generator.

## Report a problem

Open an issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Include the package version,
operating system and architecture, and a small program that reproduces the problem.
