# .NET MAUI-Designer

Der .NET MAUI-Designer zeigt eine MAUI-Seite als Bild, das Sie ändern können, unter macOS, Windows und Linux.

> **Neu und Vorschau.** Das Add-In ist Teil des Releases `v6.0.2` von [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) und funktioniert mit OpenDevelop 6.0.0 und neuer. Installieren Sie es über den **AddIn Manager**, wie in [Zusätzliche Add-Ins](extra-addins.md) beschrieben. Die Programme, die die Seiten zeichnen, sind separate Programme unter der GPL 3.0; das Paket nennt ihre Quelle.

## Voraussetzungen {#what-you-need}

- **macOS:** nichts weiter.
- **Windows:** die [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 oder neuer.

Ohne die Windows App Runtime oder GTK können Sie das XAML einer Seite bearbeiten, sie wird aber nicht gezeichnet.

## Eine Seite entwerfen {#design-a-page}

Öffnen Sie die `.xaml`-Datei einer MAUI-Seite und wählen Sie die Ansicht **Entwurf**.

- Klicken Sie auf ein Element, um es auszuwählen. Der Bereich **Eigenschaften** und die **Dokumentgliederung** folgen.
- Ziehen Sie ein Element aus der **Toolbox** auf die Seite.
- Ziehen Sie ein Element, um es zu verschieben. Ziehen Sie einen Anfasser, um seine Größe zu ändern. In einem Stapellayout ändert das Verschieben die Reihenfolge.
- Löschen, Ausschneiden, Kopieren, Einfügen und Rückgängig funktionieren über die Tasten und das Kontextmenü.
- Doppelklicken Sie auf einen Text, um ihn direkt zu ändern.
- Die Liste über dem Bild enthält die Größen eines Smartphones, eines Tablets und eines Desktops sowie das helle und das dunkle Design.

Jede Änderung wird in das XAML der Seite geschrieben.

## Bekannte Probleme {#known-issues}

- Stehen Bild und XAML nebeneinander, zeigt das XAML eine Änderung erst, nachdem Sie hineingeklickt haben. Die Änderung geht nicht verloren.
- Für MAUI-XAML gibt es keine Vervollständigung.
- Vorschauen im Android-Emulator und im iOS-Simulator sind nicht enthalten.
- Auf zwei Bildschirmen mit unterschiedlicher Skalierung kann das Bild auf einem davon unscharf wirken.

## Was ausprobiert wurde {#what-was-tried}

Die Entwickler haben das Add-In mit dem AddIn Manager in OpenDevelop 6.0.2 unter Ubuntu (ARM64) installiert. Die Seite wurde mit GTK gezeichnet, eine Schaltfläche ausgewählt, ihr Text geändert und die Datei gespeichert. Unter Windows haben sie mit der Maus eine Schaltfläche ausgewählt, verschoben und in der Größe geändert und die Änderung rückgängig gemacht, mit einem Build von kurz vor dem Release. Unter macOS haben sie einen früheren Build in OpenDevelop 6.0.1 ausprobiert. Ich habe dieses Add-In nicht ausprobiert.
