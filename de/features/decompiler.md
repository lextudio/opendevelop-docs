---
title: 'Kostenloser .NET-Decompiler und -Debugger für Windows, macOS und Linux'
description: Öffnen Sie eine DLL oder ein NuGet-Paket als schreibgeschütztes C#-Projekt, finden Sie sich in den Typen zurecht und debuggen Sie den dekompilierten Code mit Haltepunkten. Kostenlos und Open Source.
---

# Eine .NET-Bibliothek dekompilieren und debuggen

Öffnen Sie eine kompilierte Bibliothek in OpenDevelop, und sie wird zu einem schreibgeschützten C#-Projekt neben Ihrem eigenen. Sie lesen es im selben Editor, durchsuchen es mit denselben Befehlen und halten mit demselben Debugger darin an. Der Decompiler ist die Engine von [ILSpy](https://github.com/icsharpcode/ILSpy).

![Das Programm ist an einem Haltepunkt im dekompilierten Code von Newtonsoft.Json angehalten, links die Typen und unten die Variablen](../../features/images/decompiled-debugging.jpg)

Diese Seite betrifft 6.0.0 und neuer.

## Eine DLL als Projekt öffnen {#open}

Wählen Sie **Datei > Öffnen > Assembly** und dann eine `.dll`, eine `.exe` oder ein NuGet-Paket. Sie brauchen keine Projektmappe, und es ist nichts zu exportieren oder einzurichten. Die Assembly erscheint im Bereich **Projekte**.

Dort sehen Sie ihre Namespaces, Typen und Member, mit den Basistypen und abgeleiteten Typen jedes Typs. Doppelklicken Sie auf einen, um seinen Code zu öffnen.

[Eine Assembly ohne Quellcode lesen](../manual/assemblies.md) beschreibt die Schritte.

## Code debuggen, für den Sie keinen Quellcode haben {#debug}

Wenn Ihr Programm anhält, öffnen Sie im Fenster **Aufrufliste** einen Rahmen einer Bibliothek. OpenDevelop dekompiliert die Bibliothek und zeigt die Anweisung, die ausgeführt wird. Von dort an funktioniert es wie in Ihrem eigenen Code:

- Setzen Sie Haltepunkte in der dekompilierten Datei. Sie werden beim nächsten Start des Programms wieder erreicht.
- Führen Sie die Anweisungen schrittweise aus.
- Sehen Sie sich die lokalen Variablen an.

Findet der Debugger die ursprünglichen Symbole und den Quellcode der Bibliothek, zeigt er stattdessen diese. [Code ohne Quellcode debuggen](../manual/debugging.md#decompiled-code) sagt, wie das geht und was zu tun ist, wenn sich kein Code öffnet.

## Den Rest der IDE nutzen {#in-the-ide}

- **Gehe zur Definition** auf einem Typ einer Bibliothek öffnet deren Code.
- **Verweise suchen** führt von Ihrem Code in eine geöffnete Assembly und zurück.
- **Analysieren** zeigt, wo ein Typ oder Member verwendet wird.
- **IL anzeigen** öffnet den IL-Code, auch mit den C#-Anweisungen zwischen den Instruktionen.
- **Als C#-Projekt speichern** schreibt den Code in einen Ordner.

Auch die Suche, die Metadatentabellen, die Ressourcen und der Vergleich zweier Assemblys des Decompilers sind vorhanden. Wenn Sie ILSpy kennen, lesen Sie [OpenDevelop als Ersatz für ILSpy verwenden](../manual/ilspy.md).

## Gut zu wissen {#good-to-know}

- Der Code wird aus der kompilierten Datei erzeugt. Er kann anders aussehen als der ursprüngliche Quellcode, und ein gespeichertes Projekt lässt sich möglicherweise nicht ohne Änderungen erstellen.
- Eine große Bibliothek braucht Zeit, wenn Sie sie zum ersten Mal debuggen. Die Kernbibliothek von .NET brauchte auf meinem Computer 20 bis 25 Sekunden.
- Programme für .NET Framework können gelesen, aber nicht debuggt werden.

Ich habe das unter macOS und Linux ausprobiert, meist über die Automatisierung der IDE, und die Entwickler haben das Debuggen unter Windows ausprobiert. Die Seiten des Handbuchs sagen, was nicht ausprobiert wurde.

Weiter: [OpenDevelop installieren](../manual/installation.md).
