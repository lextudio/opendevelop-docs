---
description: Ein .NET-Programm in OpenDevelop debuggen. Haltepunkte, Einzelschritte, Variablen, Überwachung, Anhängen an einen Prozess und Startprofile, mit den Tastenkombinationen.
---

# Debuggen

Diese Seite verwendet ein kleines Programm. Zum Mitmachen legen Sie eine Konsolen-App wie in [Ihr erstes Projekt](first-project.md) an und
ersetzen den Inhalt von `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [C# lernen](walkthroughs/learn-csharp.md), [Ihr erstes Konsolenprogramm](walkthroughs/first-console-program.md), [Ein TypeScript-Programm schreiben](walkthroughs/first-node-program.md), [Fortgeschrittenes Debuggen](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## In einer Zeile anhalten {#stop-at-a-line}

1. Klicken Sie in den Rand links neben `total += i;`, oder setzen Sie den Cursor in die Zeile und drücken Sie F9. Eine rote Markierung zeigt den Haltepunkt.
2. Drücken Sie F5. Das Programm startet und hält an, bevor es diese Zeile ausführt.
3. Sehen Sie sich den Bereich **Lokale Variablen** an: `total` ist 0 und `i` ist 1.
   ![Das Programm ist am Haltepunkt angehalten, und der Bereich zeigt die Variablen](../../manual/images/debugging.png)

4. Drücken Sie F10, um die Zeile auszuführen. `total` wird 1.
5. Drücken Sie F5, um bis zum nächsten Erreichen des Haltepunkts fortzufahren, oder Umschalt+F5, um das Programm zu beenden.

## Befehle {#commands}

| Aufgabe | Befehl | Taste |
|---|---|---|
| Im Debugger starten | **Debuggen > Ausführen** | F5 |
| Ohne Debugger starten | **Debuggen > Ohne Debugger ausführen** | Strg+F5 (unter macOS Alt+F5) |
| Einen Haltepunkt setzen oder entfernen | **Debuggen > Haltepunkt umschalten** | F9 |
| Die Zeile ausführen | **Debuggen > Prozedurschritt** | F10 |
| In die aufgerufene Methode gehen | **Debuggen > Einzelschritt** | F11 |
| Die Methode beenden und im Aufrufer anhalten | **Debuggen > Ausführen bis Rücksprung** | Umschalt+F11 |
| Bis zum nächsten Haltepunkt ausführen | **Debuggen > Weiter debuggen** | F5 |
| Ein laufendes Programm anhalten, wo es gerade ist | **Debuggen > Unterbrechen** | |
| Das Programm beenden | **Debuggen > Prozess beenden** | Umschalt+F5 |
| Das Debuggen beenden und das Programm weiterlaufen lassen | **Debuggen > Trennen** | |

Solange das Programm angehalten ist, enthält das Kontextmenü des Editors auch **Bis zum Cursor ausführen** und **Aktive Anweisung festlegen**.

Ab 6.0.1 führt Strg+F10 (unter macOS Cmd+F10) während des Debuggens bis zur Zeile der Einfügemarke aus. Ebenfalls ab 6.0.1 bleiben Dokumente in eigenen Fenstern und Registerkartengruppen an ihrem Platz, wenn das Debuggen beginnt oder endet, und die Tastatur kehrt zum Dokument zurück.

## Haltepunkte, die mehr können {#breakpoints-that-do-more}

Klicken Sie mit der rechten Maustaste auf einen Haltepunkt, um zu ändern, wann er anhält:

- **Bedingt**: nur, wenn ein Ausdruck wahr ist, etwa `i == 2`.
- **Trefferanzahl**: nur, wenn die Zeile so oft erreicht wurde wie angegeben. Schreiben Sie `5`, `>=5` oder `%3` für jedes dritte Mal.
- **Protokollieren**: nicht anhalten, sondern eine Meldung in die Ausgabe schreiben.

Der Bereich **Haltepunkte** listet alle Haltepunkte auf. Dort können Sie einen deaktivieren, ohne ihn zu verlieren.

## Das Programm untersuchen {#look-at-the-program}

Diese Bereiche stehen im Menü **Ansicht > Debuggen**:

| Bereich | Zeigt |
|---|---|
| **Lokale Variablen** | Die Variablen der aktuellen Methode |
| **Überwachen** | Ausdrücke, die Sie eingeben |
| **Aufrufliste** | Die Aufrufe, die zur aktuellen Zeile geführt haben; doppelklicken Sie auf einen, um dorthin zu springen |
| **Threads** | Die Threads des Programms |
| **Konsole** | Wertet einen Ausdruck aus, den Sie eingeben |
| **Module** | Die geladenen Assemblys |

## Festlegen, was F5 startet {#choose-what-f5-starts}

F5 startet das Startprojekt, das Sie mit **Projekt > Als Startprojekt festlegen** bestimmen. Die Liste in der Debug-Symbolleiste enthält die
Profile aus seiner `Properties/launchSettings.json`, die Argumente, Umgebungsvariablen und URLs festlegen. Bei einem Projekt mit
mehreren Zielplattformen entscheidet sie auch, welche ausgeführt wird.

Ein Ordner, den Sie [ohne Projektmappe öffnen](projects.md#open-a-folder), kann über seine
`.vscode/launch.json` debuggt werden. Ich habe eine Konfiguration vom Typ `node` ausprobiert: Die Schaltfläche **Ausführen** der Symbolleiste startete das Programm mit seinen `args`
und hielt an einem Haltepunkt an. Dafür wird Node.js gebraucht. Andere Konfigurationstypen wurden nicht ausprobiert.

## Etwas debuggen, das schon läuft {#debug-something-that-already-runs}

**Debuggen > An Prozess anhängen** verbindet den Debugger mit einem laufenden .NET-Programm. **Debuggen > Ausführbare Datei debuggen** startet ein Programm,
das nicht zur Projektmappe gehört. Sie können sich auch anhängen, während Sie schon ein Programm debuggen.

Um das Debuggen zu beenden, wählen Sie eines davon:

| Befehl | Ein Programm, an das Sie sich angehängt haben | Ein Programm, das OpenDevelop gestartet hat |
|---|---|---|
| **Debuggen > Prozess beenden** | Läuft weiter | Wird beendet |
| **Debuggen > Trennen** | Läuft weiter | Läuft weiter |

Beide wirken auf alle Programme, die Sie debuggen. Ein angehängtes Programm läuft auch weiter, wenn Sie OpenDevelop schließen. Die beiden Befehle habe ich unter macOS mit
Konsolen-Apps ausprobiert, nicht unter Windows oder Linux, und das Schließen von OpenDevelop habe ich nicht ausprobiert.

**Debuggen > Erneut an Prozess anhängen** hängt den Debugger wieder an das letzte Programm an, auch wenn es inzwischen neu gestartet wurde. Ich habe das mit einer
Konsolen-App unter macOS ausprobiert.

## Mehrere Programme debuggen {#debug-several-programs}

Der Debugger kann mehr als ein Programm gleichzeitig debuggen, zum Beispiel mehrere [Startprojekte](projects.md#the-startup-project),
die Dienste einer [Aspire](aspire.md)-App oder einen Prozess, an den Sie sich beim Debuggen anhängen. Wenn ein Programm anhält, werden auch die anderen angehalten, und **Fortsetzen** lässt alle weiterlaufen. Damit die anderen weiterlaufen, deaktivieren Sie
**Alle Programme anhalten, wenn eines von ihnen anhält** unter **Extras > Optionen > Debugger**. Dieses gemeinsame Anhalten habe ich nicht ausprobiert.

Die Bereiche des Debuggers, **Fortsetzen** und die Schrittbefehle beziehen sich auf ein Programm. Um es zu wählen, verwenden Sie die Liste der Prozesse in der
Debug-Symbolleiste, oder doppelklicken Sie im Fenster **Prozesse** darauf. Hält ein anderes Programm an, während Sie ein angehaltenes ansehen, zeigt die
IDE es, nachdem Sie fortgesetzt haben.

**Beenden** beendet das Debuggen aller Programme. Die, an die Sie sich angehängt haben, laufen weiter.

Ich habe zwei Startprojekte und zwei Dienste einer Aspire-App unter macOS mit Apple Silicon über die Automatisierung der IDE ausprobiert:
Beide Programme wurden aufgelistet, jedes konnte gewählt werden, und **Beenden** beendete sie. Außerdem habe ich mich an ein zweites Programm angehängt: **Beenden** beendete das gestartete, und das angehängte lief weiter. Nicht ausprobiert habe ich, dass ein anderes Programm anhält, während
Sie eines ansehen.

## In ein Paket springen {#step-into-a-package}

Der Debugger kann den Quellcode eines NuGet-Pakets über SourceLink öffnen, wenn das Paket festhält, wo sein
Quellcode liegt. Der Quellcode wird heruntergeladen, wenn Sie in das Paket springen oder einen seiner Frames auswählen. Ich habe das nicht ausprobiert.

## Code debuggen, der keinen Quellcode hat {#decompiled-code}

Sie können eine Bibliothek ohne ihren Quellcode debuggen. OpenDevelop dekompiliert sie nach C#.

1. Halten Sie das Programm an, zum Beispiel an einem Haltepunkt.
2. Das Fenster **Aufrufliste** lässt die Frames von Bibliotheken weg. Klicken Sie mit der rechten Maustaste hinein und wählen Sie **Externen Code anzeigen**.
   Der dekompilierte Frame, in dem das Programm angehalten hat, steht immer in der Liste.
3. Doppelklicken Sie auf einen Frame der Bibliothek. Die dekompilierte Datei wird an der Anweisung geöffnet, die gerade ausgeführt wird.
4. Setzen Sie Haltepunkte in dieser Datei, sehen Sie sich die lokalen Variablen an, oder gehen Sie schrittweise weiter.

Die Registerkarte hat ein Schloss und **[decompiled]** hinter dem Namen, und die Bibliothek erscheint im Bereich **Projekte**. Sie können den Code lesen, aber nicht
ändern. Die Haltepunkte werden auch erreicht, wenn Sie das Programm erneut starten. Findet der Debugger die ursprünglichen Symbole und den Quellcode der
Bibliothek, zeigt er diese und dekompiliert nicht.

Sie können auch im Fenster **Module** mit der rechten Maustaste auf eine Bibliothek klicken und **Dekompilierten Code öffnen** wählen. Siehe
[Eine Assembly ohne ihren Quellcode lesen](assemblies.md).

**Einzelschritt** geht nur dann in den Code einer Bibliothek, wenn **"Nur eigenen Code"-Feature aktivieren** unter **Extras >
Optionen > Debugger** ausgeschaltet ist. Voreingestellt ist es eingeschaltet, und dann bleibt **Einzelschritt** in Ihrem eigenen Code. Ist die Option aus, hält der Debugger auch in kleinen Hilfsmethoden von .NET an; **Ausführen bis Rücksprung** bringt Sie zurück.

Eine große Bibliothek braucht bei der ersten Verwendung Zeit: Die Kernbibliothek von .NET dauerte auf meinem Computer 20 bis 25 Sekunden und in einer langsamen
virtuellen Maschine über zwei Minuten. Die Statusleiste zeigt den Fortschritt, und **Abbrechen** stoppt ihn. Der Code ist dann erst wieder verfügbar, wenn Sie das Debuggen neu starten.

Wenn kein Code geöffnet wird:

- **Code ohne Symbole beim Debuggen dekompilieren** ist vielleicht unter **Extras > Optionen > Decompiler** ausgeschaltet. Die Statusleiste sagt das dann.
- Einige Bibliotheken haben keinen Debugverzeichniseintrag, und OpenDevelop kann für sie keine Symbole erzeugen. Der Bereich **Ausgabe** sagt das.

Ich habe das unter macOS und Linux ausprobiert, die Entwickler unter Windows, mit Bibliotheken von .NET und mit Newtonsoft.Json.

## C# und C++ zusammen debuggen {#native-code}

Unter Windows x64 kann eine Debugsitzung ein C#-Programm und die C++-Bibliotheken umfassen, die es aufruft.

1. Erstellen Sie die C++-Bibliothek mit Debuginformationen, und behalten Sie ihre `.pdb`-Datei.
2. Öffnen Sie die Optionen des C#-Projekts mit **Projekt > Projektoptionen**. Wählen Sie auf der Seite **Debuggen** die Option **Auch nativen Code debuggen (C++, unter Windows x64)**.
   Sie ist standardmäßig ausgeschaltet.
3. Setzen Sie Haltepunkte in den `.cs`- und `.cpp`-Dateien, und drücken Sie F5.

Das Fenster **Aufrufliste** zeigt dann die Aufrufe beider Sprachen in einer Liste. Die lokalen Variablen und Parameter von C++-Funktionen werden mit ihren Strukturen angezeigt, und **Einzelschritt**,
**Prozedurschritt** und **Ausführen bis Rücksprung** gehen von C# nach C++ und zurück.

Die Option ist die Eigenschaft `EnableUnmanagedDebugging` des Projekts. Um sie nur für ein Startprofil einzuschalten, schreiben Sie dies in `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Was sie nicht kann:

- Sie funktioniert nur unter Windows x64. Auf anderen Systemen wird nur der C#-Code debuggt.
- Sie ist für Programme gedacht, die Sie mit F5 starten, nicht für **An Prozess anhängen**.
- Sie können die Werte von C++-Variablen ansehen, aber nicht ändern. Eine Überwachung kann nur Variablen, Member und Elemente nennen, etwa `a.b->c[1]`.
- Ein Haltepunkt in C++-Code kann keine Bedingung haben.
- Hot Reload ist ausgeschaltet. Die Ausgabe **Debuggen** sagt das.
- Das Programm endet, wenn Sie das Debuggen beenden. Sie können sich nicht davon trennen.
- C++-Code ohne Symbole hat keinen Quellcode, in dem angehalten werden kann.

C++/CLI-Bibliotheken, die mit `/clr` erstellt werden, brauchen die Option nicht: Ihr verwalteter Code wird wie C# debuggt.

Die Entwickler haben das in der IDE unter Windows x64 ausprobiert, mit einer Testversion von 6.0.0 und dem mitgelieferten Debugger. Ich habe es nicht ausprobiert.

Wie Sie auch die C++-Bibliothek in OpenDevelop öffnen und erstellen, steht unter [C++-Projekte](cpp-projects.md).

## Code ändern, während er läuft {#change-code-while-it-runs}

**Debuggen > Hot Reload starten** startet das Programm mit Hot Reload, wenn die Art des Projekts es unterstützt. Bearbeiten Sie den Code, und
wählen Sie dann **Debuggen > Hot Reload-Änderungen anwenden**. **Extras > Optionen > Debugger > Allgemein** kann Änderungen bei jedem Speichern anwenden.
Hot Reload ist ausgeschaltet, während Sie [auch C++-Code debuggen](#native-code).

C# Hot Reload funktioniert auch nach **Debuggen > An Prozess anhängen**, wenn das Programm mit der Umgebungsvariablen
`DOTNET_MODIFIABLE_ASSEMBLIES=debug` gestartet wurde und das im Ausgabeordner Ihres Projekts erstellte ist. Ich habe es
unter macOS mit einer Konsolen-App ausprobiert: Eine nicht gespeicherte Änderung wurde angewendet. Unter Linux ist es noch nicht gelaufen. Wenn das Programm keine Änderungen annehmen kann, zum Beispiel weil
die Variable fehlt, enthält die Ausgabe **Debuggen** eine Zeile, die mit „No Hot Reload:“ beginnt und den Grund nennt. Für Container siehe [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Weitere Fenster und Befehle {#more-debugger-windows}

Diesen Teil habe ich mit einer Testversion von 6.0.0 unter macOS mit Apple Silicon ausprobiert, mit einer kleinen
Konsolen-App und über die Automatisierung der IDE. Was ich nicht ausprobiert habe, ist gekennzeichnet. Die eigenen Tests des Projekts für diese Funktionen laufen unter Windows und macOS. Unter Linux wird nur grundlegendes
Debuggen geprüft.

**Weitere Fenster.** **Auto**, **Parallele Stapel**, **Speicher**, **Register** und **Disassemblierung** sind neu. **Schnellüberwachung**
(Umschalt+F9) wertet einen Ausdruck aus und verfolgt ihn, während Sie schrittweise weitergehen. Im Fenster **Threads** können Sie Threads einfrieren und wechseln
und die kennzeichnen, die Sie wiederfinden möchten; das Kennzeichnen habe ich nicht ausprobiert.

- **Aufgaben** listet die nicht abgeschlossenen Tasks des Programms auf: die `async`-Methoden, die an einem `await` warten, und die Tasks, die ein Thread ausführt. Die Liste oben in
  **Parallele Stapel** wechselt zwischen Threads und Tasks.
- **Parallele Überwachung** zeigt die Werte Ihrer Ausdrücke in jedem Aufruf der aktuellen Methode, auf allen Threads.
- **Stapelüberwachungs-Explorer** nimmt eine Stapelüberwachung an, die Sie einfügen, zum Beispiel aus einem Protokoll. Doppelklicken Sie auf eine Zeile, um zu ihrem Code in der
  geöffneten Projektmappe zu springen. Ein Pfad von einem anderen Computer wird über den Dateinamen zugeordnet.
- **Live-Struktur der visuellen Elemente** und **Live-Eigenschaften-Explorer** zeigen die Elemente eines laufenden WPF-Programms und ihre Eigenschaften. Starten Sie das Programm mit
  Hot Reload. Mit **Element auswählen** können Sie ein Element im Programm anklicken, um es im Baum zu finden, und dort einen lokalen Wert ändern. Solange das
  Programm angehalten ist, zeigen sie nichts Neues. Diese beiden habe ich nicht ausprobiert.

  Ab 6.0.1 zeigt das Hot-Reload-Badge in der Titelleiste des laufenden Programms zwei Schaltflächen dafür an, wenn Sie darauf zeigen. **Live-Struktur der visuellen Elemente** holt die IDE mit diesem Fenster in den Vordergrund, und **Element auswählen** startet oder beendet die Auswahl eines Elements.

Das Fenster **Register** enthält auch die Vektorregister und die Steuerregister für Gleitkommazahlen: `V0` bis `V31` auf ARM64 und `XMM0` bis `XMM15` auf
x64. Ein 32-Bit-x86-Programm hat keine. Sie erscheinen nur, solange der oberste Frame der Aufrufliste ausgewählt ist. Die QuickInfo eines Vektorregisters liest es als
Gleitkommazahlen doppelter und einfacher Genauigkeit und als ganze Zahlen. `V0` bis `V31` habe ich unter macOS mit Apple Silicon gesehen; x64 wurde nicht ausprobiert.

**Konsolenprogramme im Terminal.** Ein Konsolenprogramm, das Sie debuggen, läuft im Bereich **Terminal**, wo Sie seine Eingabe tippen können. Der Bereich bleibt im
Vordergrund, während Sie debuggen und nachdem das Programm beendet ist. Um die Ausgabe stattdessen in der Ausgabe **Debuggen** zu haben, schalten Sie **Konsolenprogramme im Terminalfenster ausführen, das ihre
Eingabe entgegennimmt** unter **Extras > Optionen > Debugger** aus. Konnte das Programm
nicht gestartet werden, kommt stattdessen die Ausgabe **Debuggen** nach vorn, mit dem Grund. Ein Programm,
das nicht gestartet werden kann, habe ich nicht ausprobiert.

Unter macOS und Linux läuft auch ein Konsolenprogramm, das Sie ohne Debugger starten (Ctrl+F5, unter macOS Alt+F5), im Bereich **Terminal**, gesteuert von derselben Option. Unter Windows behält es sein eigenes Konsolenfenster. **Prozess beenden** (Umschalt+F5) steht für ein solches Programm nicht zur Verfügung: Drücken Sie Ctrl+C in seiner Registerkarte oder schließen Sie die Registerkarte.

**Einen Wert ändern.** Im Fenster **Lokale Variablen** können Sie einer lokalen Variablen einen neuen Wert geben. Dort können Sie auch die Member und Arrayelemente
eines aufgeklappten Werts ändern. Das Ändern in **Überwachen**, in **Schnellüberwachung** und in der QuickInfo wurde nicht ausprobiert.

**Einen Wert finden.** **Lokale Variablen**, **Auto** und **Überwachen** haben eine Suchleiste, die einen Namen, einen Wert oder einen Typ sucht, auch in aufgeklappten Werten.
Sie ist ausgeblendet, bis Sie sie brauchen: Drücken Sie Strg+F (unter macOS Cmd+F) im Bereich, oder klicken Sie mit der rechten Maustaste neben die Zeilen und wählen Sie **Suchen**. Esc schließt sie und zeigt wieder alle Werte.
**Werte hexadezimal anzeigen** im Kontextmenü eines Werts ändert, wie alle Zahlen angezeigt werden.

**Auflistungen.** Die Schnellansicht einer Liste oder eines Arrays zeigt eine Zeile für jedes Element und eine Spalte für jedes seiner Member. Sie können die Zeilen filtern
und sortieren und in eine CSV-Datei exportieren. Ich habe das nicht ausprobiert.

**Haltepunkte, die mehr können.** Klicken Sie mit der rechten Maustaste auf einen Haltepunkt, um ihn **Temporär** zu machen, sodass er entfernt wird, sobald er das Programm anhält, um ihn mit **Filter** auf einen Thread
oder Prozess zu beschränken, oder um ihn mit **Warten auf** auf einen anderen Haltepunkt warten zu lassen. Geben Sie Haltepunkten **Bezeichnungen**, um sie im Fenster **Haltepunkte** zu gruppieren.
Das Kontrollkästchen einer Gruppe schaltet alle ihre Haltepunkte ein oder aus. **Haltepunkte exportieren** und **Haltepunkte importieren** speichern sie in einer Datei und
lesen sie wieder ein. **Filter** und **Warten auf** habe ich nicht ausprobiert.

**Sich durch das Programm bewegen.** **Ausführung bis Cursor erzwingen** geht zur Zeile des Cursors und ignoriert Haltepunkte auf dem Weg. **Nächste Anweisung anzeigen** kehrt zu der
Anweisung zurück, die als nächste ausgeführt wird, nachdem Sie anderen Code angesehen haben. Die Symbolleiste **Debuggen** listet die Threads und die Stapelframes auf, solange das Programm angehalten ist. Von diesen dreien habe ich nur das erste ausprobiert.

**Eine zweite Instanz.** **Debuggen > Neue Instanz starten** im Kontextmenü eines Projekts startet es noch einmal neben den Programmen, die Sie schon debuggen.

**Quellgeneratoren.** Ein Generator- oder Analyzerprojekt mit einem Startprofil `DebugRoslynComponent` startet mit F5, und
Haltepunkte darin werden erreicht. Ich habe das nicht ausprobiert.

**Haltepunkte und Schritte.** Ein Funktionshaltepunkt hält in einer Methode an, die Sie mit ihrem Namen angeben: **Debuggen > Neuer Funktionshaltepunkt**. Ein
Momentaufnahmepunkt zeichnet die Variablen im Fenster **Momentaufnahmen** auf, ohne das Programm anzuhalten. **Debuggen > Einzelschritt in bestimmten Aufruf**
listet die Aufrufe der Zeile auf, und Sie wählen den, in den Sie gehen möchten. **Ausführung bis hier** (Run to Click) zeigt einen Pfeil neben einer Zeile, solange das
Programm angehalten ist, und ein Klick führt es bis dorthin aus. Die Option, die die anderen Threads während eines Schritts angehalten lässt, wurde nicht ausprobiert.

**Im Editor.** Solange das Programm angehalten ist, erscheinen die Werte der Variablen in kleinen farbigen Blasen hinter den Zeilen, die sie
verwenden: blaugrau für einen Wert, orange für einen, der sich seit dem letzten Anhalten geändert hat, und hellgrün für die Dauer eines Schritts. Ein Wert, der
nicht in die Breite des Editors passt, wird gekürzt oder weggelassen, ein breiterer Editor zeigt also mehr. Um die Werte auszuschalten, deaktivieren Sie **Variablenwerte beim Debuggen
am Zeilenende anzeigen** unter **Extras > Optionen > Debugger**.

PerfTips zeigen, wie lange ein Schritt gedauert hat, und ein Datentipp kann an seiner Zeile angeheftet werden. JSON-Zeichenfolgen haben eine Schnellansicht,
die sie als Baum zeigt. Die für HTML und Bilder wurden nicht ausprobiert.

**Ausnahmen.** Wenn eine Ausnahme das Programm anhält, zeigt eine Karte unter der Zeile ihren Typ und ihre Meldung, statt einer Abfrage.

**Bibliotheken.** Der Debugger sucht die ursprünglichen Symbole einer Bibliothek in Ihren Symbolordnern und, wenn Sie es einschalten,
auf Symbolservern. Er zeigt den ursprünglichen Quellcode, bevor er auf das [Dekompilieren](#decompiled-code) zurückgreift. Ich habe das
mit Newtonsoft.Json ausprobiert. Quellcode, der in eine PDB eingebettet ist, wird auch angezeigt; das wurde nicht ausprobiert.

**Speicherabbilder.** **Debuggen > Speicherabbild debuggen** öffnet eine Dumpdatei, sodass Sie ihre Threads, Stapel und Variablen lesen können.
Das Speicherabbild muss vom selben Betriebssystem und derselben Architektur stammen wie die IDE. Ich habe ein Speicherabbild geöffnet, das die .NET-Laufzeit beim Absturz eines
Programms geschrieben hat (`DOTNET_DbgEnableMiniDump=1`), und eines, das ich an einem Haltepunkt mit **Debuggen > Speicherabbild speichern unter** gespeichert habe.

**Nur eigener Code.** Die Option unter **Extras > Optionen > Debugger** ist anfangs eingeschaltet. Ist
die Option aus, geht **Einzelschritt** [in Bibliotheken](#decompiled-code).

## Wenn ein Haltepunkt nicht erreicht wird {#if-a-breakpoint-is-not-hit}

- Erstellen Sie die Debugkonfiguration. Releasecode ist optimiert, sodass es eine Zeile vielleicht nicht mehr für sich allein gibt.
- Erstellen Sie erneut, wenn sich der Code seit dem letzten Erstellen geändert hat.
