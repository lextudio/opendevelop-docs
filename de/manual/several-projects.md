# Mehrere Projekte in einer Projektmappe

Ein echtes Programm ist oft mehr als ein Projekt: eine App und eine Klassenbibliothek, die sie verwendet. Diese Seite erstellt genau das und führt es aus. Zu den anderen Befehlen des Bereichs **Projekte** siehe [Projekte und Projektmappen](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Mit mehreren Projekten arbeiten](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Mit der App beginnen {#start-with-the-app}

Legen Sie wie in [Ihr erstes Projekt](first-project.md) eine **Console App** namens `App` an. Ihre Projektmappe ist `App.slnx`.

## Eine Klassenbibliothek hinzufügen {#add-a-class-library}

Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf die Projektmappe und wählen Sie **Hinzufügen > Neues Projekt**, um ein zweites Projekt hinzuzufügen, zum Beispiel eine **Class Library** namens `Lib`. **Hinzufügen > Vorhandenes Projekt** fügt ein Projekt hinzu, das schon auf dem Datenträger liegt. Für diese Seite wurde die Bibliothek außerhalb der IDE erstellt und zu `App.slnx` hinzugefügt; der Schritt **Neues Projekt** wurde nicht ausgeführt.

Geben Sie der Bibliothek eine Klasse:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Die Bibliothek muss dieselbe .NET-Version wie die App oder eine ältere als Ziel haben. Hat sie eine neuere, bricht der Build mit `NU1201: Project Lib is not compatible with net10.0` ab. Ändern Sie `TargetFramework` in der Projektdatei der Bibliothek auf die Version der App. Die Vorlage der Konsolen-App bietet .NET 10 an, wenn dessen Laufzeit installiert ist, und die Vorlage Class Library kann .NET 11 anbieten, prüfen Sie es also.

## Den Verweis hinzufügen {#add-the-reference}

1. Klicken Sie mit der rechten Maustaste auf das Projekt `App` und wählen Sie **Verweis hinzufügen**, oder wählen Sie es aus und dann **Projekt > Verweis hinzufügen**.
2. Im Fenster **Verweis hinzufügen - App** listet die Registerkarte **Projekte** die anderen Projekte der Projektmappe auf. Aktivieren Sie das Kontrollkästchen von `Lib`.
3. Wählen Sie **Hinzufügen**.

`App.csproj` hat jetzt eine Zeile `<ProjectReference Include="../Lib/Lib.csproj" />`. Die Registerkarte **Durchsuchen** fügt stattdessen eine Assembly vom Datenträger hinzu. Hat die Projektmappe kein anderes Projekt, sagt die Registerkarte **Projekte** das.

## Verwenden und ausführen {#use-it-and-run}

Ersetzen Sie den Code von `Program.cs`:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Wählen Sie **Erstellen > Projektmappe erstellen**. Der Build erstellt zuerst `Lib` und dann `App`, weil `App` darauf verweist. Führen Sie `App` mit **Debuggen > Ohne Debugger ausführen** aus. Das Programm gibt `Hello, OpenDevelop!` aus.

## Welches Projekt startet {#which-project-starts}

Ausführen und Debuggen starten das Startprojekt, hier `App`. Eine Bibliothek kann nicht starten. Um das Startprojekt zu ändern oder mehrere Programme zusammen zu starten, siehe [Das Startprojekt](projects.md#the-startup-project).
