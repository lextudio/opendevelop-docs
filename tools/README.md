---
title: 'OpenDevelop tools: standalone apps built on the IDE'
description: OpenWharf, OpenDecompile and OpenProbe are single-purpose apps that run one OpenDevelop extension without the IDE. This page says what each one is and what state it is in.
---

# Standalone tools {#standalone-tools}

OpenWharf, OpenDecompile and OpenProbe are small apps for one job each. Each is an OpenDevelop add-in that also loads in the IDE, started
on its own, with its own name and icon and only the windows it needs. You do not need the IDE, and the apps do not share
settings with it.

| App | What it does |
|---|---|
| [OpenWharf](openwharf.md) | Manage containers, images, volumes and networks, and edit Dockerfile and Compose files |
| [OpenDecompile](opendecompile.md) | Open .NET assemblies and read them as C#, as in ILSpy |
| [OpenProbe](openprobe.md) | Profile a .NET program, take heap snapshots and memory dumps, and open captures |

## State of these apps {#state-of-these-apps}

These apps are new, and I have only run them locally:

- They were built and tried on macOS with Apple silicon only. Windows and Linux were not tried.
- No release builds them yet, and there is nothing to download. This page will say so when that changes.
- A build is about 180 to 200 MB unpacked, because each app carries its own .NET runtime. Packed, it is about 50 MB.

The same features are in OpenDevelop 6.0, as add-ins. The pages [Dockerfile highlighting and completion](../manual/dockerfile.md),
[Use OpenDevelop as an ILSpy replacement](../manual/ilspy.md) and [Extra AddIns](../manual/extra-addins.md) describe them there.

## How they are made {#how-they-are-made}

An app of this kind is the OpenDevelop window and add-in loader with a product file, which names the app, its icon, and the parts of the
IDE that it shows. The features come from the extension, the same one that the IDE loads. The design is in
[keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md), and it is experimental.
The About box of each app names OpenDevelop as its host.
