# NuGet-Pakete

Ein NuGet-Paket ist eine Bibliothek, die Sie einem Projekt hinzufügen. OpenDevelop fügt Pakete im Fenster **Pakete verwalten** hinzu, aktualisiert und entfernt sie und schreibt das Ergebnis in die Projektdatei.

Diese Schritte wurden unter macOS mit einem Windows Forms-Projekt und der Paketquelle nuget.org ausprobiert.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ein NuGet-Paket verwenden](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Ein Paket hinzufügen {#add-a-package}

1. Wählen Sie im Bereich **Projekte** das Projekt aus.
2. Wählen Sie **Projekt > Pakete verwalten**. Das Fenster öffnet sich mit der Registerkarte **Verfügbar** und einer Liste beliebter Pakete.
3. Geben Sie einen Namen in das Suchfeld ein und drücken Sie Enter, oder wählen Sie ein Paket aus der Liste. Der Bereich rechts zeigt Einzelheiten des ausgewählten Pakets, etwa Autor, Version, Lizenz und Abhängigkeiten.
4. Klicken Sie in der Zeile des Pakets auf **Hinzufügen**.

![Das Fenster „Pakete verwalten“ mit der Registerkarte „Verfügbar“](../../manual/images/manage-packages.png)

OpenDevelop fügt der Projektdatei eine Zeile hinzu, zum Beispiel:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

Das Paket wird beim nächsten Erstellen wiederhergestellt. **Projekt > Pakete wiederherstellen** lädt die Pakete, auf die ein Projekt verweist, herunter, ohne zu erstellen. Bis dahin steht auf der Registerkarte **Installiert** beim Paket „Not restored yet“.

**Pakete wiederherstellen** verwendet das SDK, das Sie unter **Extras > Optionen > Allgemein > .NET SDK** gewählt haben. Im [eingeschränkten Modus](workspace-trust.md) läuft es nicht. Ich habe beides unter macOS ausprobiert.

## Ein Paket entfernen oder aktualisieren {#remove-or-update-a-package}

Die Registerkarte **Installiert** listet die Pakete des Projekts auf. Klicken Sie in einer Zeile auf **Entfernen**, um ein Paket herauszunehmen; seine Zeile wird aus der Projektdatei entfernt. Die Registerkarte **Updates** listet die Pakete auf, für die es eine neuere Version gibt. Sie war beim Test leer, das Aktualisieren wurde also nicht ausprobiert.

Das Fenster hat weitere Registerkarten: **Zuletzt verwendet**, **Abhängigkeiten**, **Konsolidieren** und **Zentrale Pakete**. Sie wurden nicht ausprobiert.

## Pakete der gesamten Projektmappe {#solution-packages}

Ab 6.0.1 arbeitet **Pakete verwalten** auch mit allen Projekten zugleich. Wählen Sie die Projektmappe im Bereich **Projekte** aus, klicken Sie mit der rechten Maustaste darauf und wählen Sie **Pakete verwalten...**. Das funktioniert mit Projekten im SDK-Stil. Eine Projektmappe mit nur einem Projekt zählt als dieses Projekt.

- **Installiert** hat eine Zeile für jedes Paket mit der höchsten Version, die ein Projekt verwendet. Die Details führen die Projekte und ihre Versionen auf.
- **Updates** führt ein Paket auf, sobald ein Projekt zurückliegt. **Alle aktualisieren** aktualisiert jedes Projekt, das zurückliegt.
- **Verwalten** in einer Zeile führt die Projekte auf, jedes mit einem Kontrollkästchen. In **Installiert** und **Verfügbar** bedeutet ein Häkchen, dass das Projekt das Paket hat: Setzen Sie es, um das Paket zu installieren, und entfernen Sie es, um das Paket zu entfernen. Ein Projekt, das das Paket bereits hat, behält seine Version. Um die Version zu ändern, verwenden Sie **Updates** oder **Konsolidieren**. In **Updates** können Sie nur Projekte ankreuzen, die eine ältere Version haben.

Wenn Ihre Projektmappe die Versionen in `Directory.Packages.props` führt, ändert ein Update die gemeinsame Version. Es gilt dann auch für Projekte, die Sie nicht angekreuzt haben; diese werden beim nächsten Erstellen wiederhergestellt. Ein Projekt mit `VersionOverride` ändert nur seine eigene Version. Diese Versionen erscheinen auch im Paket-Manager, im Bereich **Projekte** und im Bereich **Eigenschaften**.

Ein Projekt mit mehreren `PackageReference`-Einträgen für ein Paket, zum Beispiel einem für jedes Zielframework, wird nicht aktualisiert. Die Meldung fordert Sie auf, die Projektdatei zu bearbeiten. `packages.config` wird hier nicht unterstützt.

## Während ein Vorgang läuft {#package-operations}

Ab 6.0.1 sagt die Zeile am unteren Rand des Fensters, was gerade geschieht, mit einem Fortschrittsbalken darüber. Sie nennt jede Änderung und ihre Nummer, etwa **Serilog wird in Lib auf 4.4.2 aktualisiert (2 von 4)**. Zuerst werden alle Projekte geändert und dann gemeinsam wiederhergestellt. Während der Wiederherstellung zeigt die Zeile die Zeit und die letzte Zeile der Ausgabe.

Drücken Sie **Abbrechen** neben der Zeile oder Esc, um anzuhalten. Was bis dahin wiederhergestellt ist, bleibt, und der Rest wird zurückgenommen. Das Schließen des Fensters bricht nicht ab.

Wenn ein Projekt nicht wiederhergestellt werden kann, erhält seine Datei wieder den vorherigen Stand, wie in Visual Studio. Die anderen Projekte bleiben geändert. In `Directory.Packages.props` werden die Versionen, die das fehlgeschlagene Projekt verwendet, zurückgesetzt, und zwar für alle Projekte. OpenDevelop überschreibt keine Datei, die andere Änderungen enthält, und die Meldung sagt das.

## Paketquellen {#package-sources}

Die Dropdownliste über dem Suchfeld legt fest, wo gesucht wird. Die Liste ist die unter **Extras > Optionen > Paketverwaltung > Paketquellen**. Aktivieren Sie **Vorabversionen einschließen**, um Vorschauversionen zu sehen; das wurde nicht ausprobiert.

## Die Signaturprüfung {#signatures}

NuGet prüft die Signatur eines Pakets, bevor es installiert wird. Schlägt diese Prüfung auf Ihrem Computer fehl, obwohl das Paket in Ordnung ist, können Sie sie unter macOS und Linux abschalten: Aktivieren Sie **Signaturen von NuGet-Paketen nicht prüfen** unter **Extras > Optionen > Paketverwaltung > Allgemein**. Ohne die Prüfung bemerkt niemand ein gefälschtes oder verändertes Paket, lassen Sie sie also eingeschaltet, sofern Sie dies nicht brauchen. Unter Windows prüft NuGet immer. Diese Option habe ich nicht ausprobiert.

## Die Paket-Manager-Konsole {#the-package-manager-console}

**Ansicht > Paket-Manager-Konsole** öffnet im Bereich **Terminal** eine Registerkarte namens „Package Manager Console“ mit dem Namen des Projekts. Sie öffnete sich und zeigte eine leere Eingabeaufforderung. Was sie annimmt, wurde nicht ausprobiert.
