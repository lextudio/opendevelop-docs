---
title: OpenAvalon-Beispiele
description: Echte Anwendungen, die mit OpenAvalon gebaut sind, der quelloffenen Distribution von WPF und Windows Forms, etwa eine IDE und ein Workflow-Designer.
---

# OpenAvalon-Beispiele

Diese Anwendungen verwenden OpenAvalon. Beide begannen als WPF-Programme für Windows, und beide sind Open Source, sodass Sie nachlesen können, wie sie es gemacht haben.

| Anwendung | Was sie ist | Vorher | Mit OpenAvalon |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | Eine IDE für C# und .NET | SharpDevelop, für Windows | Windows, macOS und Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | Ein Designer für Workflows | .NET Framework 4.5.2, für Windows | .NET 10, für Linux, macOS und Windows |

## OpenDevelop {#opendevelop}

[OpenDevelop](/de/) ist die IDE, die SharpDevelop fortführt, entwickelt von LeXtudio. SharpDevelop lief nur unter Windows. Mit OpenAvalon läuft dieselbe Art von WPF-Oberfläche unter Windows, macOS und Linux: Docking, Codeeditor, Designer, Debugger, Terminal und viele Toolfenster.

![OpenDevelop mit seinem WPF-Designer](../../manual/images/designer.png)

Sie ist auch der größte Test von OpenAvalon: [Ihre eigenen Tests starten die echte IDE und steuern sie](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Features](../features/README.md) · [Quellcode](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

[Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) von Andrei Oros zeigt, wie man einen Designer für Windows Workflow Foundation in die eigene Anwendung einbaut. Das Original von 2014 braucht das .NET Framework und Windows. Im Dezember 2026 hat sein Autor es auf .NET 10 und OpenAvalon umgestellt, mit [CoreWF](https://github.com/UiPath/CoreWF) als Workflow-Laufzeit.

![Rehosted Workflow Designer, an einem Haltepunkt in einem Flussdiagramm angehalten](/openavalon/showcase/rehosted-workflow-designer.png)

*Bild: Andrei Oros, aus dem Repository des Projekts, [MIT-Lizenz](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Mehr als vorher:** Die neue Version kann einen Workflow debuggen, mit Haltepunkten, Einzelschritten und Aufrufliste. Das Original konnte das nicht.
- **Open Source hilft:** Microsofts eigener Workflow-Designer wurde nie portiert. Dieser basiert auf dem Designer in den [OpenDevelop-Add-Ins](https://github.com/lextudio/opendevelop-addins).
- **Wo er läuft:** Linux, macOS und Windows, wie sein Autor in der Beschreibung des Projekts sagt.

[Quellcode](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Was sich gegenüber der Windows-Version geändert hat](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Zeigen Sie Ihre Anwendung {#show-your-application}

Verwenden Sie OpenAvalon, oder stellen Sie gerade ein Programm darauf um? Pull Requests, die dieser Seite weitere Anwendungen hinzufügen, sind willkommen, auch für noch nicht abgeschlossene Arbeit.

Bearbeiten Sie [diese Seite](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) im [Dokumentationsrepository](https://github.com/lextudio/opendevelop-docs) und geben Sie an:

- was die Anwendung ist, mit einem Link dazu
- worauf sie vorher lief und auf welchen Systemen Sie sie mit OpenAvalon ausprobiert haben
- was noch nicht funktioniert, falls Sie etwas wissen

Sie können ein Bild hinzufügen, das wir zeigen dürfen, in `public/openavalon/showcase/`. Englisch genügt; wir übersetzen den Text ins Chinesische.

Wenn Sie lieber keinen Pull Request erstellen möchten, [eröffnen Sie ein Issue](https://github.com/lextudio/openavalon/issues) mit denselben Angaben.

Um ein eigenes WPF-Programm zu übertragen, beginnen Sie mit [Ein WPF- oder Windows Forms-Programm migrieren](../ui-framework/migrating.md).
