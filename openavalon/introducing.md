---
title: Introducing OpenAvalon
description: Meet OpenAvalon, an open-source distribution of WPF and Windows Forms that brings a familiar programming model to more platforms.
---

# Introducing OpenAvalon

**Familiar WPF. More possibilities.**

OpenAvalon is an open-source distribution of WPF and Windows Forms, maintained by LeXtudio. It brings together the open-source projects LibreWPF, LibreWinForms and ProGPU, and adds our own design work and patches. With it, developers can build on their XAML and .NET experience on the desktop, on mobile devices and on the web.

## A familiar place to start {#a-familiar-place-to-start}

Use XAML, controls, layouts, styles and data binding to create an application. Explore Windows, macOS and Linux on the desktop, iOS and Android on mobile, and WebAssembly in the browser. The same view can be shared across targets, while each application adapts to its platform and screen.

OpenDevelop uses OpenAvalon for its WPF-based IDE on Windows, macOS and Linux. It is one application built with OpenAvalon; yours can use it without OpenDevelop.

## A path to new possibilities {#a-path-to-new-possibilities}

The XAML source generator turns XAML into code at build time and supports typed binding paths. F# projects can use generated XAML too. NativeAOT provides a path to ahead-of-time native publishing for supported applications, while the browser host uses WebGPU.

OpenAvalon packages are preview releases. API compatibility, rendering, accessibility, printing and deployment support vary by platform and application; test the paths your project needs. Mobile and browser development require their platform workloads and tools.

## Built in the open {#built-in-the-open}

OpenAvalon builds on Microsoft's open-source WPF and Windows Forms, and on LibreWPF, LibreWinForms and ProGPU. We take in new work from these projects and offer our repairs and improvements back to them. We thank their maintainers and contributors: without them, there would be no OpenAvalon.

OpenAvalon's own code uses the [MIT License](https://github.com/lextudio/openavalon/blob/main/LICENSE). The [third-party notices](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) list the projects it includes and their licenses.

[Get the packages](/ui-framework/use-openavalon) · [Browse the source](https://github.com/lextudio/openavalon) · [Explore the samples](https://github.com/lextudio/openavalon/tree/main/samples)
