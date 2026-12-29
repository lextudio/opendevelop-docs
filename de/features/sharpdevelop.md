---
title: 'SharpDevelop für das heutige .NET: was sich in OpenDevelop geändert hat'
description: OpenDevelop führt SharpDevelop auf dem heutigen .NET fort, unter Windows, macOS und Ubuntu. Was geblieben ist, was ersetzt wurde und was Sie vor dem Umstieg wissen sollten.
---

# Von SharpDevelop kommend

OpenDevelop ist ein Fork von SharpDevelop, entstanden im Juli 2026 mit der gesamten Historie des Codes. SharpDevelop selbst wird nicht mehr
entwickelt. Die Versionsnummern laufen weiter: Das erste Release von OpenDevelop war 5.2, nach SharpDevelop 5.1.

## Was geblieben ist {#what-stayed}

Die Arbeitsumgebung mit ihren Bereichen, der Editor AvalonEdit, die Designer für WPF und Windows Forms und ein Programm, das mit
Add-Ins wächst. Es ist weiterhin kostenlos und Open Source.

## Was sich geändert hat {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Systeme | Windows | Windows, macOS und Ubuntu; [andere Linux-Distributionen](../manual/installation.md#supported-systems) nach bestem Bemühen |
| Ihre Projekte | .NET Framework | Projekte im SDK-Stil für das heutige .NET |
| C# und Visual Basic | NRefactory | Roslyn |
| Debugger | Ein eigener, für .NET Framework | SharpDbg, für .NET |
| Designer | In der IDE | In eigenen Prozessen, sodass ein Fehler die IDE nicht beendet |
| Add-In-API | Der AddIn-Baum | [OpenDevelop.Extensibility](../../extensibility/README.md); der AddIn-Baum ist veraltet |

## Vor dem Umstieg {#before-you-switch}

- Stellen Sie ein Projekt aus SharpDevelop zuerst auf den SDK-Stil und auf das heutige .NET um. OpenDevelop unterstützt nur
  [Projekte im SDK-Stil](../manual/projects.md#sdk-style) und debuggt keine Programme für .NET Framework.
- Ein Add-In für SharpDevelop muss angepasst werden. Siehe [Umstieg von der API des AddIn-Baums](../../extensibility/from-addin-tree.md).

Die [Geschichte](../../history/README.md) erzählt alles ausführlich. Weiter: [OpenDevelop installieren](../manual/installation.md).
