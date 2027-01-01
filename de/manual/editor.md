# Code bearbeiten

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Code lesen und verbessern](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Vervollständigung {#completion}

In C#- und Visual Basic-Dateien und in anderen Sprachen mit Sprachunterstützung öffnet sich beim Tippen eine Liste von Vorschlägen. Tippen Sie weiter, um sie einzugrenzen, verwenden Sie die Pfeiltasten zum Bewegen und drücken Sie Tab oder Enter, um den ausgewählten Eintrag einzufügen.

![Die Liste der Vorschläge nach der Eingabe von plants. in einer C#-Datei](../../manual/images/completion.png)

- Strg+Leertaste öffnet die Liste selbst.
- Strg+Umschalt+Leertaste zeigt die Parameter der Methode, die Sie aufrufen.

**Extras > Optionen > Text-Editor > Codevervollständigung** legt fest, wann sich die Liste öffnet und welche Tasten einen Eintrag einfügen.

Die Liste verrät Ihnen auch mehr, wie im Bild:

- Neben einem Namen sehen Sie seine Parameter und am Ende der Zeile seinen Typ oder Namespace. Die getippten Buchstaben sind fett, und ein veraltetes Member ist durchgestrichen.
- Die Schaltflächen unter der Liste zeigen nur bestimmte Arten von Einträgen, etwa Methoden oder Typen. Zeigen Sie auf eine Schaltfläche, um ihre Art zu sehen.
- **Nicht importiert** blendet die Einträge ein oder aus, deren Namespace Ihre Datei noch nicht verwendet. OpenDevelop merkt sich diese Wahl.
- Eine Taste wie `.` oder `(` fügt den Eintrag nur dort ein, wo die Sprache das erlaubt. Wo Sie einen neuen Namen tippen, etwa den Parameter eines Lambdas, fügen nur Tab und Enter einen ein.
- In Sprachen mit Sprachserver kann Tab das ganze Wort an der Einfügemarke ersetzen, wenn der Server das unterstützt.

Wie viel Sie sehen, hängt von der Sprache ab. Das Bild stammt von Windows. Die Schaltflächen und die Tasten habe ich noch nicht ausprobiert.

## Hinweise beim Lesen {#hints-while-you-read}

Der Editor zeigt mehr von dem, was die Sprache weiß. Das funktioniert in C# und in jeder Sprache, deren Sprachserver es anbietet.

![C#-Code mit Inlayhinweisen, einem hervorgehobenen Symbol und Gliederungsmarkierungen im Rand](../../manual/images/editor-language.png)

- **Inlayhinweise** sind kleine graue Texte in der Zeile. Sie nennen den Parameter, an den ein Wert geht (`scale:`, `label:`), und den Typ, für den `var` steht (`: double`). Sie sind im Bild oben zu sehen.
- **Hervorgehobene Vorkommen**: Setzen Sie die Einfügemarke auf ein Symbol, und seine anderen Verwendungen in der Datei erhalten einen Hintergrund.
- **Die Parameterhilfe** öffnet sich, wenn Sie in einem Aufruf ein Komma eingeben, und der Parameter, bei dem Sie sind, ist fett. Laut den Versionshinweisen öffnet sie sich auch bei `(` und mit Strg+Umschalt+Leertaste und listet die Überladungen einer Methode auf.

  ![Parameterhilfe für Square.Area mit dem zweiten Parameter in Fettschrift](../../manual/images/parameter-help.png)

- **Die Gliederung** folgt der Struktur des Codes, siehe [Gliederung](#folding).

Inlayhinweise können unter **Extras > Optionen > Text-Editor > Markierungen und Liniale** mit **Inline-Parameter- und Typhinweise anzeigen** ausgeschaltet werden. **Symbole hervorheben** auf derselben Seite schaltet die Vorkommen aus.

## Glühbirne {#light-bulb}

Wenn OpenDevelop den Code an der Einfügemarke korrigieren oder verbessern kann, zeigt es eine Glühbirne. Klicken Sie darauf, um die Vorschläge zu sehen. Sie stammen von Roslyn und von den Analyzern Ihres Projekts.

## Navigieren {#moving-around}

| Ziel | Befehl | Tastenkombination |
|---|---|---|
| Eine Zeile, ein Typ oder eine Datei | **Suchen > Gehe zu** | Strg+G |
| Die Definition eines Symbols | **Suchen > Gehe zu Definition** | F12 oder Strg+Klick |
| Die Implementierung eines Schnittstellenmembers | **Suchen > Gehe zu Implementierung** | Strg+F12 |
| Der Typ einer Variablen oder eines Members | **Suchen > Gehe zu Typdefinition** | |
| Alle Verwendungen eines Symbols | **Suchen > Verweise suchen** | Umschalt+F12 |
| Die Stellen, die eine Methode aufrufen | **Suchen > Aufrufer suchen** | |
| Die Methoden, die eine Methode aufruft | **Suchen > Aufgerufene Funktionen suchen** | |
| Abgeleitete Typen und Überschreibungen | **Suchen > Abgeleitete Symbole suchen** | F6 |
| Basistypen und -member | **Suchen > Basissymbole suchen** | Alt+Pos1 |
| Die passende Klammer | **Suchen > Zur passenden Klammer** | Strg+] |
| Die nächste Registerkarte | **Fenster > Nächstes Fenster** | Strg+Tab |

**Suchen > Gehe zu** (Strg+G) listet kurz nach dem Tippen auch die Symbole der Projektmappe auf, etwa Typen und Methoden. Die Aufrufer und die aufgerufenen Methoden werden im Bereich **Suchergebnisse** angezeigt. „Gehe zu Implementierung“ und „Gehe zu Typdefinition“ springen an die Stelle. Was sie tun, wenn es mehrere Stellen gibt, wurde nicht ausprobiert.

In einer großen Projektmappe kann **Verweise suchen** eine Minute oder länger dauern. Die Statusleiste zeigt, dass es läuft, und die Schaltfläche **Abbrechen** dort beendet es.

### Wie oft etwas verwendet wird {#openlens}

In C# und Visual Basic sagt eine Zeile über jedem Typ und Member, wie oft er verwendet wird, etwa „3 references“. Das ist OpenLens. Klicken Sie darauf, um die Liste der Stellen zu sehen. Eine Zählung endet bei „99+ references“, wie in Visual Studio. Die Liste enthält dennoch alle, in einer großen Projektmappe kann das Öffnen aber eine Minute oder länger dauern; die Statusleiste zeigt, dass die Suche läuft.

Ein Lesezeichen markiert eine Zeile, zu der Sie zurückkehren möchten. Strg+K, Strg+K setzt oder entfernt eines, und Strg+K, Strg+N und Strg+K, Strg+P springen zum nächsten und zum vorherigen. Der Bereich **Lesezeichen** listet alle auf.

## Ziehen und Ablegen {#drag-and-drop}

Sie können die Maus zwischen OpenDevelop und anderen Programmen verwenden:

- Legen Sie eine Datei auf dem Editor ab, um sie zu öffnen.
- Ziehen Sie ausgewählten Text in ein anderes Programm oder Text aus einem anderen Programm in den Editor. Escape bricht das Ziehen ab.

Das wurde unter Windows ausprobiert, ebenso das Kopieren von Text in Notepad und zurück. Unter macOS und Linux habe ich es nicht ausprobiert.

## Einfügen und Überschreiben {#insert-and-overwrite}

Die Statusleiste zeigt **EINFG**, während das Tippen Text einfügt, und **ÜB**, während es den Text nach der Einfügemarke überschreibt. Die Einfg-Taste wechselt zwischen beiden, wie in Visual Studio. Mac-Tastaturen haben keine Einfg-Taste. Das habe ich noch nicht ausprobiert.

## Suchen und Ersetzen {#find-and-replace}

**Suchen > Suchen** (Strg+Umschalt+F) und **Suchen > Ersetzen** (Strg+H) durchsuchen die Auswahl, das aktuelle Dokument, alle geöffneten Dokumente, das Projekt oder die Projektmappe. Sie akzeptieren reinen Text, Platzhalter und reguläre Ausdrücke. **Alle suchen** listet jeden Treffer im Bereich **Suchergebnisse** auf. F3 geht zum nächsten Treffer.

## Umbenennen {#rename}

Setzen Sie die Einfügemarke auf ein Symbol und wählen Sie **Suchen > Umbenennen**, oder drücken Sie Strg+R, Strg+R. Das ändert das Symbol überall in der Projektmappe, anders als Suchen und Ersetzen, das nur Text vergleicht.

Ab OpenDevelop 6.0.2 geben Sie den neuen Namen in ein Feld ein, das im Editor über dem alten Namen liegt. Unter dem Feld stehen die Optionen **Überladungen umbenennen** (bei Membern wie Methoden), **Kommentare einbeziehen** und **Zeichenfolgen einbeziehen**; sie sind anfangs aus. Mit Enter benennen Sie um. Mit Escape oder einem Klick an eine andere Stelle brechen Sie ab. Kann ein Name nicht verwendet werden, wird das Feld rot, zeigt den Grund und bleibt offen. Frühere Versionen fragen den neuen Namen in einem Dialog ab. Ein Name aus .NET oder aus einem Paket, etwa `Console`, lässt sich nicht umbenennen; die Statusleiste weist darauf hin.

## Formatierung {#formatting}

Das Menü **Bearbeiten > Format** rückt ein, formatiert neu und kommentiert Code aus, ändert die Groß-/Kleinschreibung, sortiert Zeilen und wandelt zwischen Tabulatoren und Leerzeichen um. Auch das Kontextmenü des Editors hat Befehle zum Auskommentieren, Einrücken und Neuformatieren des Codes.

**Neu formatieren** (Strg+K, Strg+D) funktioniert auch in Projektdateien und anderen XML-Dateien. Es formatiert die Auswahl oder, wenn nichts ausgewählt ist, die ganze Datei. Es ändert nur den Leerraum zwischen dem Markup. Eine Datei, die kein wohlgeformtes XML ist, bleibt, wie sie ist, und die Fehlerliste sagt, warum. Ich habe den Fall der ganzen Datei über das Kontextmenü in einer `.xml`-Datei unter macOS mit Apple Silicon ausprobiert, aber weder eine Auswahl noch eine Projektdatei noch die Tastenkombination.

Der Editor kann das beim Speichern tun. Wählen Sie unter **Extras > Optionen > Text-Editor > Verhalten** unter **Speichern** die Option **Dokument beim Speichern und Alles speichern formatieren**. Die Option daneben entfernt und sortiert beim Speichern die `using`-Direktiven. Beide sind zunächst ausgeschaltet. Ich habe das Formatieren mit **Datei > Speichern** bei einer C#-Datei ausprobiert; die Option für `using` habe ich nicht ausprobiert.

### EditorConfig {#editorconfig}

Hat der Ordner einer Datei oder ein übergeordneter eine Datei `.editorconfig`, übernimmt der Editor daraus diese Einstellungen:

- den Einzugsstil, die Einzugsgröße und die Tabulatorbreite;
- `insert_final_newline` und `trim_trailing_whitespace`, beim Speichern.

Eine Einstellung in der Datei hat Vorrang vor derselben Einstellung unter **Extras > Optionen**. Nachdem Sie eine `.editorconfig`-Datei geändert haben, wählen Sie **Bearbeiten > Format > EditorConfig: Neu laden**. **Bearbeiten > Format > EditorConfig: Wirksame Einstellungen anzeigen** zeigt, was für die geöffnete Datei gilt.

## Große Dateien {#large-files}

Eine Datei mit mehr als 3.000.000 Zeichen wird mit dem Hinweis **Große Datei** geöffnet. Laut dem Hinweis funktionieren Syntaxfärbung, Suchen, Bearbeiten und die Vervollständigung mit Strg+Leertaste weiterhin, während semantische Farbgebung, Live-Diagnosen, OpenLens, Inlayhinweise, Gliederung und Vervollständigung beim Tippen für diese Datei ausgeschaltet sind. Ich habe nur geprüft, dass der Hinweis erscheint und die Datei Syntaxfärbung hat.

## Große Projektmappen {#large-solutions}

Nachdem Sie eine Projektmappe mit vielen Projekten geöffnet haben, dauert es eine Weile, bis Fehler und Verweiszahlen erscheinen, vor allem auf einem langsamen Computer. Die Vervollständigung wartet nicht darauf: OpenDevelop unterbricht das Zählen, während es die Liste erstellt. Die Entwickler haben das mit der Projektmappe von OpenDevelop selbst unter Ubuntu auf einem Computer mit vier Prozessoren ausprobiert: Die Vervollständigungsliste kam nach ein bis zwei Sekunden, während das Zählen weiterlief, und Fehler erschienen und verschwanden innerhalb von 20 Sekunden.

## Chinesisch, Japanisch oder Koreanisch eingeben {#typing-chinese-japanese-or-korean}

Text, den Sie unter macOS oder Linux mit einer Eingabemethode zusammensetzen, ist unterstrichen, bis Sie ihn übernehmen. Ein **Rückgängig** entfernt dann den ganzen Text. Das habe ich nicht ausprobiert.

## Nicht gespeicherte Dateien {#unsaved-files}

OpenDevelop fragt beim Schließen nach jeder geänderten Datei, auch nach einer, die zu keiner geöffneten Projektmappe gehört. Ich habe es mit zwei Textdateien über die Automatisierung der IDE unter macOS ausprobiert: Abbrechen ließ die IDE geöffnet, und Speichern schrieb beide Dateien.

OpenDevelop kopiert außerdem alle paar Sekunden den nicht gespeicherten Text. Nach einem Absturz oder Stromausfall bietet der nächste Start an, ihn wiederherzustellen. Ab OpenDevelop 6.0.2 öffnet **Wiederherstellen** auch die Projektmappe oder den Ordner wieder und setzt dann den Text in die zugehörigen Dateien ein.

## Gliederung {#folding}

Klicken Sie auf die Markierung links neben einem Block, um ihn zuzuklappen. Strg+M, Strg+M tut dasselbe für den Block an der Einfügemarke, Strg+M, Strg+L für alle Blöcke. **Bearbeiten > Gliederung > Nur Definitionen anzeigen** klappt die Methodenrümpfe zu.

## Codevorlagen {#code-templates}

Eine Codevorlage ist ein kurzes Wort, das für ein Stück Code steht. Geben Sie das Wort ein und drücken Sie Tab, um den Code einzufügen. Sie können die Vorlagen unter **Extras > Optionen > Codeerstellung > Codevorlagen** ändern und eigene hinzufügen.

## Anzeigeoptionen {#display-options}

**Extras > Optionen > Text-Editor** enthält die Seiten für den Editor:

- **Allgemein**: Zeilennummern, die Minimap, Zeilenumbruch, Gliederung und die Verweiszahlen über Typen und Membern. Die Minimap zeigt die ganze Datei am rechten Rand, zwischen Text und vertikaler Bildlaufleiste. Sie ist standardmäßig ausgeschaltet.
- **Markierungen und Liniale**: Leerzeichen, Tabulatoren, die aktuelle Zeile, ein Spaltenlineal, hervorgehobene Symbole und Inlayhinweise.
- **Verhalten**: Tabulatoren, Einzug und das Mausrad.

Zu Schriftarten und Farben siehe [Schriftarten, Farben und Designs](appearance.md).

## Was ausprobiert wurde {#what-was-tried}

In einer Testversion von 6.0.0 unter macOS mit Apple Silicon, über die Automatisierung der IDE. Die Prüfungen stehen in `tests/check-features.py`.

In einem C#-Konsolenprojekt:

- die drei Inlayhinweise im Bild oben, die hervorgehobenen Verwendungen von `area` und die Gliederung der beiden Klassen und von `Main`;
- die Parameterhilfe nach der Eingabe eines Kommas (`double Square.Area(int scale, string label)`, mit `string label` als aktivem Parameter) und nach der Eingabe von `(` bei einem Aufruf einer Methode mit zwei Überladungen, wobei beide aufgelistet wurden;
- das Symbol `Square` unter **Gehe zu**;
- **Gehe zu Implementierung** von `IShape.Area` zu `Square.Area`, **Gehe zu Typdefinition** von einer Variablen zu ihrer Klasse und **Aufrufer suchen** (eine Stelle gefunden);
- **Aufgerufene Funktionen suchen** auf `Main`: zwei Stellen gefunden, `Calc.Add` und der Konstruktor von `Calc`; `Console.WriteLine` wurde nicht aufgelistet;
- die Minimap war zu Beginn ausgeschaltet und erschien, nachdem ich sie eingeschaltet hatte.

In einem Visual Basic-Konsolenprojekt: Die Vervollständigung nach `name.` listete 122 Einträge auf, darunter `Chars`; der Hover auf `name` sagte `(local variable) name As String`; die Glühbirne bot 7 Aktionen in einer Zeile an, etwa **Extract method**; und der Buildfehler `'Len' is not a member of 'String'` wurde auch im Editor markiert. Inlayhinweise oder hervorgehobene Verwendungen erschienen in Visual Basic nicht.

Mit dem HTML-Sprachserver (`vscode-langservers-extracted`, siehe [HTML-IntelliSense](html-intellisense.md)): Die Links `other.html` und `x.png` wurden gefunden, die Gliederung funktionierte, beide Tags eines Elements wurden hervorgehoben, der Hover auf `div` beschrieb das Element, **Format Document** rückte mit Tabulatoren ein, und die Vervollständigungsliste öffnete sich nach der Eingabe von `<`. Der Server bot keine Schnellkorrekturen an: Die IDE antwortete, dass er keine Codeaktionen verarbeitet.

Nicht ausprobiert: Strg+Umschalt+Leertaste, das Ausschalten der Inlayhinweise und Hervorhebungen, andere Sprachserver, Windows und Linux. Die Automatisierung hat keine Möglichkeit, diese Tastenkombination zu drücken oder diese Optionen zu ändern, und ich habe die Fenster nicht von Hand durchgeklickt. Die Glühbirne hat keinen Rahmen.
