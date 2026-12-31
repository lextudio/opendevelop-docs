---
title: 'Kostenloser Open-Source-Debugger für C# und .NET in einer IDE'
description: Debuggen Sie .NET-Programme unter Windows, macOS und Linux mit bedingten Haltepunkten, Protokollmeldungen, Anhängen an einen Prozess, dekompiliertem Quellcode und mehreren Programmen gleichzeitig.
---

# .NET-Programme debuggen

OpenDevelop debuggt .NET-Programme unter Windows, macOS und Linux. Sein Debugger ist [SharpDbg](https://github.com/MattParkerDev/sharpdbg), ein in C# geschriebenes Open-Source-Projekt von Matt Parker. OpenDevelop verwendet [einen Fork](https://github.com/lextudio/sharpdbg) mit eigenen Änderungen.

![Ein an einem Haltepunkt angehaltenes Programm mit seinen Variablen](../../manual/images/debugging.png)

## Was Sie tun können {#what-you-can-do}

- An einer Zeile anhalten, nur unter einer Bedingung oder nach einer bestimmten Anzahl von Treffern. Ein Haltepunkt kann auch eine Meldung schreiben, ohne anzuhalten.
- Schrittweise ausführen, bis zur Einfügemarke laufen und die nächste auszuführende Zeile festlegen.
- Variablen, Überwachungsausdrücke, die Aufrufliste und die Threads ansehen und einen Ausdruck auswerten.
- An ein bereits laufendes .NET-Programm anhängen.
- Dekompilierten Quellcode öffnen, wenn eine Bibliothek keine Symbole hat.
- Mit den Profilen aus `launchSettings.json` starten.

## Das richtige Werkzeug finden {#jobs}

| Sie möchten | Verwenden Sie |
|---|---|
| Die Werte sehen, während Sie den Code lesen | Das Programm ist angehalten: Sie erscheinen hinter den Zeilen, die sie verwenden, und ein geänderter Wert hat eine andere Farbe |
| Nur anhalten, wenn es darauf ankommt | Ein Haltepunkt mit einer Bedingung, einer Trefferanzahl oder einer, der auf einen anderen Haltepunkt wartet |
| In eine Bibliothek ohne Quellcode schauen | [Dekompilierter Code](decompiler.md), mit Haltepunkten |
| Einem bereits laufenden Programm folgen | **Debuggen > An Prozess anhängen** |
| Einen Client und seinen Server debuggen | [Mehrere Startprojekte](../manual/several-projects.md) |
| Herausfinden, warum ein Programm abgestürzt ist | **Debuggen > Speicherabbild debuggen** |
| Eine einzelne Datei debuggen | [C#-Dateien ohne Projekt](csharp-scripts.md) |
| Auf einem Telefon debuggen | [Android- und iOS-Apps](mobile.md) |

Die ersten beiden, das Speicherabbild und der dekompilierte Code benötigen 6.0.0 oder neuer.

<a id="new-in-600-rc5"></a><a id="new-in-600-rc8"></a><a id="new-in-600-rc10"></a><a id="600-rc5-新增"></a><a id="600-rc5-新增功能"></a><a id="new-in-6-0-0-rc8"></a><a id="new-in-6-0-0-rc10"></a>

## Neu in 6.0.0 {#new-in-6-0-0}

Die meisten davon habe ich mit Testversionen von 6.0.0 unter macOS ausprobiert. [Debuggen](../manual/debugging.md#more-debugger-windows) sagt, was funktioniert hat und was nicht. Unter Linux ist nur das grundlegende Debuggen geprüft.

- Mehrere Programme gleichzeitig debuggen, etwa [mehrere Startprojekte](../manual/several-projects.md).
- Im Code einer Blazor WebAssembly-Seite in einem Chromium-Browser anhalten.
- Die Dienste einer [Aspire](../manual/aspire.md)-App mit dem Aspire-Add-In debuggen.

- Weitere Debuggerfenster: Auto, Aufgaben, Parallele Stapel, Parallele Überwachung, Speicher, Register, Disassemblierung, Schnellüberwachung und Stapelüberwachungs-Explorer.
- Die Live-Struktur der visuellen Elemente eines laufenden WPF-Programms.
- Einen Wert während des Debuggens ändern, in den Variablenfenstern und im Tooltip.
- Funktionshaltepunkte, temporäre und abhängige Haltepunkte, Haltepunktgruppen, Momentaufnahmepunkte, Einzelschritt in bestimmten Aufruf, „Zum Klicken ausführen“ und Ausführung bis Cursor erzwingen.
- Mit „Erneut an Prozess anhängen“ wieder an das letzte Programm anhängen.
- Eine Ausnahmekarte unter der Zeile, PerfTips, angeheftete Datentipps und Schnellansichten für JSON und Bilder.
- Die ursprünglichen Symbole und den Quellcode einer Bibliothek, noch vor dem Decompiler.
- Ein Speicherabbild über **Debuggen > Speicherabbild debuggen** öffnen.
- [Code ohne Quellcode debuggen](../manual/debugging.md#decompiled-code): in einer dekompilierten Bibliothek Haltepunkte setzen und schrittweise ausführen.

[Debuggen](../manual/debugging.md) im Handbuch enthält die Befehle und Tastenkombinationen.

## Nicht unterstützt {#not-supported}

Programme für .NET Framework.
