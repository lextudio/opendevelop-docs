# OpenAvalon

[OpenAvalon](/de/openavalon/) ist eine quelloffene Distribution von WPF und Windows Forms, gepflegt von LeXtudio. Es bringt ein vertrautes Programmiermodell auf Desktop-, Mobil- und Browserziele. OpenDevelop verwendet OpenAvalon, und andere Anwendungen können es ohne OpenDevelop verwenden. Die Pakete sind Vorschaureleases, und die Kompatibilität hängt von Anwendung und Plattform ab.

OpenAvalon vereint den Code dreier Open-Source-Projekte von Wiesław Šoltés, LibreWPF, LibreWinForms und ProGPU, und fügt unsere eigene Gestaltungsarbeit und Patches hinzu. Wir sind für diese Projekte dankbar: Wir übernehmen ihre neue Arbeit und bieten ihnen unsere Änderungen zurück an. Die Pakete heißen `OpenAvalon.*` und passen zueinander, sodass Ihr Programm nur auf sie verweist.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein WPF- oder Windows Forms-Programm auf jedem System ausführen](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Wie Text gezeichnet wird {#how-text-is-drawn}

Layout und Glyphenpositionen kommen aus der eigenen Grafikengine von OpenAvalon, daher brechen Zeilen in jedem Modus an denselben Stellen um. Nur die Pixel der Glyphen unterscheiden sich. Sie können vom Rasterizer des Systems stammen und sehen dann wie der Text anderer Programme dort aus, oder von OpenAvalons eigenem (ProGPU) und sehen dann auf jedem System gleich aus.

Unter Windows geht es hier um Fenster, die OpenAvalons eigener Renderer zeichnet, was ein optionaler Modus ist. Gewöhnliche WPF-Fenster verwenden dort den eigenen Renderer von WPF.

| System | Modus | Gut für | Grenzen | Wie Sie ihn erhalten |
|---|---|---|---|---|
| Windows | **ClearType**, durch DirectWrite: Rot, Grün und Blau werden getrennt abgedeckt | Der schärfste Text auf gewöhnlichen LCD-Bildschirmen bei 100 % und das, was WPF-Programme normalerweise zeigen | Braucht ein deckendes Fenster. Farbige Ränder zeigen sich, wenn der Text vergrößert wird, auch in Screenshots | Standard, wenn ClearType in Windows eingeschaltet ist; `UseClearType` = `true` |
| Windows | **Graustufen**, durch DirectWrite: eine Abdeckung je Pixel | Keine farbigen Ränder. Auch auf transparenten Fenstern und in zwischengespeicherten Ebenen richtig. Das Erscheinungsbild von WinUI | Bei 100 % etwas weicher als ClearType | Standard, wenn ClearType in Windows ausgeschaltet ist; `UseClearType` = `false` |
| macOS | **Core Text**, mit Schriftglättung: eine Abdeckung je Pixel | Nah an nativen Mac-Programmen, mit etwas kräftigeren Stämmen. Keine farbigen Ränder. Unterstützt variable Schriftarten | Sieht anders aus als dasselbe Programm auf anderen Systemen | `UseNativeGlyphRasterization` = `true` |
| Linux, 64 Bit | **FreeType**, ohne Hinting, Stämme leicht verstärkt | Nah an anderen Linux-Programmen | Braucht `libfreetype.so.6`. Variable Schriftarten werden von OpenAvalon gezeichnet | `UseNativeGlyphRasterization` = `true` |
| Alle | **OpenAvalons eigener** | Auf jedem System dasselbe Erscheinungsbild | Sieht anders aus als die anderen Programme des Systems | Standard unter macOS und Linux; unter Windows `UseNativeGlyphRasterization` = `false`. Auf iPad, Android und im Browser bislang der einzige Modus |

Welchen Sie wählen sollten:

- **Stellen Sie unter Windows nichts ein** für ein normales Desktopprogramm. **Wählen Sie dort Graustufen** für transparente Fenster oder wenn Sie Bilder Ihres Programms erstellen.
- **Schalten Sie den Rasterizer des Systems ein** für macOS und Linux, wenn Ihr Programm dort wie die anderen aussehen soll. OpenDevelop tut das auf beiden; unter macOS schaltet **Text wie unter macOS zeichnen** in seinen Optionen ihn aus.
- **Wählen Sie OpenAvalons eigenen**, wenn es überall gleich aussehen muss.

### Den Modus festlegen {#set-the-text-mode}

In der Projektdatei:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Oder im Code, mit der Klasse `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` wird auf dieselben zwei Arten festgelegt. Eine Änderung zeigt sich, wenn das Fenster das nächste Mal gezeichnet wird.

### Wenn ein anderer Modus übernimmt {#when-another-mode-takes-over}

- Wo ClearType nicht funktionieren kann, wird der Text in Graustufen gezeichnet. `UseClearType` ändert außerhalb von Windows nichts, und Text, der dort ClearType verlangt, wird von OpenAvalon selbst gezeichnet.
- OpenAvalon zeichnet die Glyphen, die der Rasterizer des Systems nicht zeichnet: gedrehten Text unter Windows und unter macOS und Linux Farbglyphen und Größen unter 6 oder über 48 physischen Pixeln.
- `TextOptions.TextRenderingMode` an einem Element hat Vorrang vor den Einstellungen.
- Die Umgebungsvariable `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` schaltet den Rasterizer des Systems auf jedem System aus. Verwenden Sie sie zum Vergleichen.

Unter Windows haben die Entwickler die Modi mit DirectWrite verglichen, mit der Schriftart Inter in 12 bis 24 Pixeln, auf einer Skala von 0 bis 255: ClearType weicht höchstens um 4 ab, Graustufen höchstens um 2 und OpenAvalons eigenes Zeichnen im Mittel um 13 bis 36.

Dieser Abschnitt beschreibt OpenAvalon 12.0.0-preview.242. Ich habe unter macOS ein Programm mit beiden Einstellungen erstellt, die Modi aber nicht auf jedem System verglichen. Verfügbarkeit von Schriftarten und Eingabemethoden unterscheiden sich je nach Plattform. Zu den Texteinstellungen von OpenDevelop siehe [Schriftarten, Farben und Designs](/de/manual/appearance#editor-font).

## WPF und Windows Forms in einem Programm {#wpf-and-windows-forms-in-one-program}

Ein Programm kann beide Frameworks verwenden, und das Repository hat ein Beispiel dafür (`WpfWinFormsHello`). Sie teilen sich einen Teil des darunterliegenden Stapels, noch nicht alles davon:

| Schicht | Stand |
|---|---|
| Text und Rendering | Geteilt: Beide Frameworks zeichnen über `OpenAvalon.Rendering` und `OpenAvalon.Text` (Schriftarten, Shaping, Glyphenrasterung, Rich Text) |
| Eingabemethode und Dateidialoge | Geteilt: Eine Kopie des Codes bedient WPF und Windows Forms |
| WebView2 | Geteilt: Die Steuerelemente von WPF und Windows Forms sitzen auf demselben WebView2-Kern |
| Barrierefreiheit unter macOS | Geteilt: Eine Brücke zu den nativen Barrierefreiheits-APIs bedient beide |
| Laufzeitassemblys | Geteilt: eine Kopie von `System.Private.Windows.Core` und Accessibility |
| Zwischenablage und Drag & Drop mit anderen Programmen | Ab 12.0.0-preview.225 geteilt. Unter Windows behält WPF seinen eigenen Zwischenablagecode |
| Fenster und Popups, Monitore, Meldungs-, Farb- und Schriftartdialoge | Noch nicht geteilt: Jedes Framework hat seine eigenen |
| `WindowsFormsHost` (Windows Forms innerhalb von WPF) | Funktioniert unter macOS und Linux (arm64, Wayland und X11). Unter Windows erscheint das gehostete Formular im WPF-Fenster; Eingabe, Fokus und Größenänderung darin wurden nicht geprüft |

Ich habe das aus der Unterstützungsmatrix des Repositorys gelesen und die Beispiele für diese Seite nicht ausgeführt. „Rich Text ist geteilt“ ist der Entwurf des Textstapels; ich habe es nicht gesondert geprüft.

## Jeden Tag von einem großen Programm verwendet {#used-every-day-by-a-large-program}

OpenDevelop ist ein großes WPF-Programm: eine IDE mit Docking, Codeeditor, Designern, Terminal, Debugger und vielen Toolfenstern. Sie läuft mit OpenAvalon unter Windows, macOS und Linux, und ihre eigenen Tests starten die echte IDE und steuern sie: Sie laufen unter Windows und Linux in der Continuous Integration und unter macOS auf dem eigenen Mac des Entwicklers. Ein Problem in Layout, Eingabe, Text, Popups oder Fenstern zeigt sich daher zuerst in OpenDevelop, und es wird in OpenAvalon behoben. Das ist mehr Nutzung, als die eigenen Beispiele eines Frameworks bekommen. Es ersetzt nicht das Testen Ihres eigenen Programms auf jedem Ziel.

## Was OpenAvalon bietet {#what-openavalon-provides}

Neben dem Ausführen von WPF- und Windows Forms-Programmen auf dem Desktop bietet OpenAvalon:

| Feature | Was Sie davon haben | Stand |
|---|---|---|
| XAML-Quellgenerator | Kompiliert XAML in Code, mit typisierten Bindungspfaden, wo ein Datentyp angegeben ist | Unter Windows, macOS, Linux, iOS und Android ausgeführt |
| C#, Visual Basic und F# gleichermaßen | Das SDK gibt allen dreien den Startcode. Der XAML-Quellgenerator unterstützt Visual Basic mit demselben Generator, der Visual Basic schreibt, und F# mit einem MSBuild-Werkzeug. Der F#-Weg hat keine C#-Ausdrücke und kein Hot Reload | Beispiele für F# und für Visual Basic mit dem Generator und mit kompiliertem XAML (BAML) öffnen ihr Fenster unter macOS, Windows und Linux (x64 und ARM64). Dass sie richtig zeichnen, wurde nur unter macOS geprüft |
| NativeAOT | Kompiliertes XAML mit nativer Veröffentlichung für unterstützte Anwendungspfade | Ein Prototyp unter macOS mit Apple Silicon; unter iOS wurde eine App im Voraus kompiliert und auf dem Simulator und einem iPad ausgeführt; anderswo geplant. Nicht jedes WPF-Feature funktioniert mit Trimming oder AOT |
| Mobilgeräte | iOS- und Android-Heads, die eine gemeinsame Anwendung ausführen | Ausgeführt wurde auf dem iOS-Simulator und dem Android-Emulator, Telefone sind also eine Vorschau. Das Frame-Pacing auf einem Android-Gerät und ein signierter Store-Build wurden nicht ausprobiert |
| Browser | Ein Browser-Head: dieselbe WPF-Ansicht auf einem WebGPU-Canvas in WebAssembly, auf .NET 11, mit Mono AOT zum Veröffentlichen. Eingabe, Zwischenablage, Touch, Mauszeiger und Eingabemethoden (über TextCore) werden von der Seite weitergeleitet | Eine Vorschau. Der Head hat keine Barrierefreiheit, keine Webansicht, kein Drucken, keine Dateidialoge und kein Windows Forms. In Chromium und Safari unter macOS und in Safari auf einem iPhone ausprobiert (erstes Bild nach etwa 12 Sekunden mit Mono AOT und Brotli). Braucht die Workload `wasm-tools` und einen Browser mit WebGPU und WebAssembly exnref (Chrome 137 oder neuer). Nicht ausprobiert: Firefox, ein echtes Android-Telefon und ein Linux-Desktop mit GPU. Ein Browser hat keine Systemschriftarten, eine Anwendung für Chinesisch, Japanisch oder Koreanisch liefert also ihre eigene Schriftart mit |
| Webinhalte | Das Steuerelement `WebBrowser` mit der Webansicht des Systems | Funktioniert unter macOS, iOS und Android; nicht unter Linux. Es hat kein `Document`, und seine Seite liegt über allem anderen, was WPF im Fenster zeichnet |
| WebView2 | Die WebView2-API in Microsofts Namespaces, als `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) über der Webansicht des Systems. Sie ist eine Teilmenge von Microsofts API (37 von 127 Typen des Kerns), Code wird also nur dann unverändert kompiliert, wenn er diese Teilmenge verwendet. Die `WebBrowser` von WPF und Windows Forms laufen darauf | Ab preview.199: macOS, der iOS-Simulator, der Android-Emulator und Windows (x64 und ARM64), mit Cookies, Hostobjekten, Berechtigungen, Downloads und neuen Fenstern. Unter Windows bestand das WPF-Beispiel 40 von 42 Prüfungen; die zwei fehlgeschlagenen betreffen Downloads, die enthalten, aber nicht vollständig geprüft sind. Das Windows Forms-Steuerelement wurde unter Windows nicht ausprobiert. Es gibt kein Backend für Linux oder den Browser |
| Zwischenablage und Drag & Drop | Text, HTML, RTF, Bilder, Dateien und eigene Formate, ausgetauscht mit anderen Programmen, für WPF und Windows Forms | Ab 12.0.0-preview.225, unter Windows, macOS und Linux. Ziehen zu und von anderen Programmen funktioniert auf Telefonen und im Browser nicht. Die [Hinweise zu OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) listen die Grenzen auf. Unter Windows mit einem WPF- und einem Windows Forms-Programm ausprobiert: Einfügen eines Bildes aus dem Snipping Tool und Ablegen einer Datei aus dem Datei-Explorer. Die anderen Formate, das Ziehen aus einem Programm heraus, macOS und Linux wurden nicht ausprobiert |
| Drucken in WPF | CUPS unter macOS und Linux, der Druckbildschirm des Systems unter iOS und Android | Auf diesen Systemen ausgeführt. Windows Forms druckt nur unter Windows |
| Barrierefreiheit | Plattformbrücken von WPF-Automatisierungspeers zu den nativen Barrierefreiheits-APIs | Teilweise unter Windows, macOS, iOS und Android und nicht vorhanden unter Linux und im Browser. Noch kein Screenreader hat sie qualifiziert. Testen Sie mit den Hilfsmitteln, die Sie unterstützen |
| `WindowsFormsHost` | Hosten von Windows Forms innerhalb von WPF | Funktioniert unter macOS und Linux (arm64). Unter Windows erscheint das gehostete Formular; Eingabe, Fokus und Größenänderung wurden nicht geprüft |

Aktuelle Beispiele und ihre getesteten Konfigurationen finden Sie im [OpenAvalon-Repository](https://github.com/lextudio/openavalon/tree/main/samples).

## Die Pakete holen {#get-the-packages}

[Die OpenAvalon-Pakete verwenden](use-openavalon.md) erklärt die Paketquelle, die SDK-Version und den XAML-Quellgenerator.

## Ein Problem melden {#report-a-problem}

Eröffnen Sie ein Issue in [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Geben Sie die Paketversion, das Betriebssystem und die Architektur an und ein kleines Programm, das das Problem reproduziert.
