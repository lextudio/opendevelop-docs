# UI-Framework

OpenAvalon bringt ein vertrautes WPF-Programmiermodell auf Desktop-, Mobil- und Browserziele. OpenDevelop selbst verwendet OpenAvalon, um seine auf WPF basierende IDE unter Windows, macOS und Linux auszuführen. Die OpenAvalon-Pakete sind Vorschaureleases; testen Sie Ihre Anwendung auf jedem Ziel, bevor Sie ein Release planen.

[Erkunden Sie OpenAvalon](/de/openavalon/), um zu sehen, was es auf jeder Plattform bietet.

## Hier beginnen {#start-here}

1. [Ihr erstes OpenAvalon-Programm](first-program.md): Erstellen Sie ein kleines Programm und führen Sie es auf Ihrem System aus.
2. [Ein WPF- oder Windows Forms-Programm migrieren](migrating.md): Ändern Sie ein vorhandenes Projekt Schritt für Schritt.
3. [OpenAvalon](openavalon.md): was es bietet, darunter XAML-Kompilierung, Mobil- und Browserhosts, Barrierefreiheit und Drucken.
4. [Die OpenAvalon-Pakete verwenden](use-openavalon.md): die Paketquelle hinzufügen und den XAML-Quellgenerator einschalten.

## Woraus es besteht {#what-it-is-made-of}

OpenAvalon führt WPF- und Windows Forms-Programme unter Windows, macOS und Linux aus und WPF-Programme auf iOS, Android und im Browser in WebAssembly. Ein Programm kann WPF, Windows Forms oder beides verwenden. Die Grafikengine darunter zeichnet mit Metal, Vulkan oder Direct3D 12 und im Browser mit WebGPU. Normalerweise wählen Sie die Teile nicht selbst: Das `OpenAvalon.Sdk` bringt sie mit.

OpenAvalon wird wie OpenDevelop von LeXtudio gepflegt. Sein eigener Code steht unter der [MIT-Lizenz](https://github.com/lextudio/openavalon/blob/main/LICENSE); die [Hinweise zu Drittanbietern](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) listen die enthaltenen Projekte und ihre Lizenzen auf.

## Woher es kommt {#where-it-comes-from}

OpenAvalon vereint den Code dreier Open-Source-Projekte von Wiesław Šoltés: LibreWPF, LibreWinForms und ProGPU. Sie stehen unter der MIT-Lizenz, und wir sind für sie dankbar. LeXtudio fügt eigene Gestaltungsarbeit und Patches hinzu, übernimmt neue Arbeit aus diesen Projekten, bietet ihnen seine Änderungen zurück an und veröffentlicht Pakete, die zueinander passen.

## Verglichen mit Microsofts WPF und Windows Forms {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systeme | Windows | Windows, macOS und Linux |
| Stand | Unterstütztes Produkt | Vorschau |
| Teil des .NET SDK | Ja | Nein, die Projektdatei nennt das Paket `OpenAvalon.Sdk` |
| Drucken und Barrierefreiheit | Ja | Unterscheiden sich je nach Distribution und Plattform; siehe [OpenAvalon](openavalon.md) |

OpenDevelop funktioniert mit beiden. Ziehen Sie für ein neues Projekt in Betracht, mit `OpenAvalon.Sdk` zu beginnen, auch wenn das Programm zunächst für Windows ist: Es funktioniert am besten mit OpenDevelop. Die Projektvorlagen sind enthalten, die Entwurfsansicht funktioniert unter Windows, macOS und Linux, und das Programm kann später auf den anderen Systemen laufen. [Ihr erstes OpenAvalon-Programm](first-program.md) zeigt, wie Sie beginnen.

Wählen Sie Microsofts Version, wenn Sie ein unterstütztes Produkt statt einer Vorschau brauchen. Die Entwurfsansicht eines Projekts, das sie verwendet, ist nur unter Windows verfügbar.

## Hilfe erhalten {#getting-help}

Fragen, Ideen und Fehlerberichte sind alle als [GitHub-Issues in OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) willkommen, ob es um die IDE oder um OpenAvalon geht. Geben Sie die Paketversion, das Betriebssystem und die Architektur an und ein kleines Programm, das das Problem reproduziert.
