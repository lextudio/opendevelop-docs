---
layout: home
pageClass: openavalon-page
title: 'OpenAvalon: familiar WPF, more possibilities'
titleTemplate: false
description: Build .NET applications with a familiar WPF programming model across desktop, mobile and the web.
hero:
  name: OpenAvalon
  text: Familiar WPF. More possibilities.
  tagline: One familiar programming model, across desktop, mobile and the web. An open-source distribution of WPF and Windows Forms, maintained by LeXtudio.
  image:
    src: /openavalon/mark.svg
    alt: OpenAvalon mark
  actions:
    - theme: brand
      text: Get the packages
      link: /ui-framework/use-openavalon
    - theme: alt
      text: Explore the source
      link: https://github.com/lextudio/openavalon
    - theme: alt
      text: Meet OpenAvalon
      link: /openavalon/introducing
features:
  - title: Familiar WPF
    details: Work with XAML, controls, layouts, styles and data binding in a familiar .NET application model.
  - title: Across platforms
    details: Explore Windows, macOS, Linux, iOS, Android and WebAssembly with a coordinated set of packages.
  - title: XAML at build time
    details: The XAML source generator creates code at build time and offers typed binding paths.
  - title: NativeAOT
    details: Compile supported application paths ahead of time and explore native deployment.
  - title: Built for real applications
    details: OpenDevelop uses OpenAvalon to bring its WPF-based IDE to Windows, macOS and Linux.
    link: /openavalon/showcase
    linkText: See the showcase
  - title: Open development
    details: OpenAvalon builds on Microsoft's open-source WPF and Windows Forms, and on LibreWPF, LibreWinForms and ProGPU. LeXtudio maintains it and adds its own design work and patches.
---

## Showcase {#showcase}

**OpenDevelop** is a whole IDE for C# and .NET, with visual designers, a debugger and a terminal. It grew out of SharpDevelop, which ran only on Windows. With OpenAvalon it runs on Windows, macOS and Linux.

[![OpenDevelop with its WPF designer](../manual/images/designer.png)](/openavalon/showcase#opendevelop)

**Rehosted Workflow Designer**, a WPF program from 2014 for the .NET Framework, now runs on Linux and macOS too.

[![Rehosted Workflow Designer, stopped at a breakpoint in a flowchart](/openavalon/showcase/rehosted-workflow-designer.png)](/openavalon/showcase#rehosted-workflow-designer)

*Picture: Andrei Oros.*

[More about these applications](/openavalon/showcase)

## Start exploring {#start-exploring}

OpenAvalon packages are preview releases on nuget.org. Capabilities and application compatibility vary by platform.
Start with the [package guide](/ui-framework/use-openavalon), read the [introduction](/openavalon/introducing), browse the [samples](https://github.com/lextudio/openavalon/tree/main/samples), and see [platform details](/ui-framework/openavalon) before choosing a deployment target.

## One view, many places {#one-view-many-places}

OpenAvalon carries the WPF application model beyond a single desktop. Its SDK brings together the framework, native
platform hosts and graphics components in a coordinated release. [Explore the sample applications](https://github.com/lextudio/openavalon/tree/main/samples).

![OpenAvalon wellness showcase running on macOS, iOS, Android and the web](/openavalon/poster-preview184.png)

These are captures of the same wellness showcase from an earlier OpenAvalon preview. The browser image uses WebGPU. The dashboard uses demonstration data and does not provide medical advice.
It is adapted from the cross-platform XsgApp sample.

OpenAvalon is not affiliated with or endorsed by Microsoft.
