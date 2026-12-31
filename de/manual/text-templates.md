# Textvorlagen (T4)

Eine T4-Vorlage ist eine Datei mit der Erweiterung `.tt`, die eine andere Datei schreibt: eine Klasse, eine Liste von Konstanten, eine Textdatei. Das Add-In **Text Templating** führt solche Vorlagen in OpenDevelop aus. Führen Sie alle Vorlagen der Projektmappe mit **Extras > T4-Vorlagen verarbeiten** aus.

Diese Schritte wurden unter macOS (Apple Silicon) mit einem Console-App-Projekt in einer Testversion von 6.0.0 ausprobiert. 5.9.8 habe ich nicht ausprobiert.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Code mit einer Vorlage generieren](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Eine Vorlage einrichten {#set-up-a-template}

Der Befehl führt nur Vorlagen aus, deren Projektelement einen Generator nennt. Um eine solche Vorlage zu erhalten, klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt, wählen **Hinzufügen > Neues Element** und dann **Text Template (.tt)**. OpenDevelop schreibt den Generator dann in die Projektdatei. Laut Programmcode tut **Hinzufügen > Neue Datei** das nicht. Ich habe beides nicht ausprobiert.

Ich habe die Zeilen selbst geschrieben, so wie Visual Studio sie schreibt:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Ohne das Element `Generator` überspringt der Befehl die Vorlage, und der Bereich **Ausgabe** meldet, dass sie kein benutzerdefiniertes Tool hat. Die Generatoren sind `TextTemplatingFileGenerator`, der die Vorlage ausführt, und `TextTemplatingFilePreprocessor`, der eine Klasse schreibt (siehe unten).

Im Test wurden die `.tt`- und `.ttinclude`-Dateien nicht im Bereich „Projekte“ aufgeführt, öffnen Sie sie also mit **Datei > Öffnen**.

Ab 6.0.1 verweisen `$(TargetDir)` und `$(TargetPath)` in einer Vorlage auf die Erstellungsausgabe des Projekts.

## Eine Vorlage ausführen {#run-a-template}

Die Vorlage `Hello.tt` war:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Ich habe das Projekt einmal erstellt und dann **Extras > T4-Vorlagen verarbeiten** gewählt. Die Datei `Hello.txt` erschien neben der Vorlage mit den Zeilen `Line 1`, `Line 2` und `Line 3`. Der Protokolltext, den OpenDevelop in seine Konsole schreibt, enthielt keinen Fehler. Die Ausgabedatei beginnt mit einer Bytereihenfolgemarke.

Anmerkungen aus dem Test:

- Die Ausgabedatei erhält die Erweiterung aus der Direktive `output`. Eine Vorlage ohne diese Direktive schrieb eine `.cs`-Datei, die Codedateierweiterung des C#-Projekts.
- Wenn die Vorlage eine `.cs`-Datei schrieb, fügte OpenDevelop sie der Projektdatei als `Compile`-Element mit `DependentUpon` auf die Vorlage und `AutoGen` auf `True` hinzu, und die Datei erschien im Bereich „Projekte“.
- Eine `.ttinclude`-Datei wurde mit `<#@ include file="Common.ttinclude" #>` gelesen, und ein Klassenfeatureblock (`<#+ ... #>`) darin funktionierte: Ein Wert aus der Include-Datei erschien in der Ausgabe.
- Der Text `$(ProjectName)` im Rumpf der Vorlage wurde unverändert geschrieben. Laut Programmcode werden Projekt- und Projektmappenplatzhalter wie `$(ProjectDir)` in Pfaden von Direktiven ersetzt; ich habe nur den Fall mit Text ausprobiert.

## Eine Vorlage speichern {#saving-a-template}

Ich habe `Hello.tt` geöffnet, `v1` in `v2` geändert und die Datei gespeichert. `Hello.txt` enthielt dann `v2`, ohne dass ich den Befehl erneut ausgeführt habe.

## Eine Klasse erzeugen, die zur Laufzeit läuft {#generate-a-class-that-runs-at-run-time}

Mit dem Generator `TextTemplatingFilePreprocessor` ist die Ausgabe nicht der Text, sondern eine C#-Klasse. Für eine Vorlage `Pre.tt` schrieb er `Pre.cs` mit dem Namespace `T4Demo` und einer Klasse `Pre` mit einer Methode `TransformText()` und einer Basisklasse `PreBase`. Ein Programm, das sie aufruft, habe ich nicht kompiliert.

## Fehler in einer Vorlage {#errors-in-a-template}

Eine Vorlage mit einem Syntaxfehler (`<# int x = ; #>` in Zeile 2) schreibt keine Ausgabedatei. Das Speichern der Vorlage setzte einen Eintrag in die **Fehlerliste**: „Invalid expression term ';'“, mit der Datei `Broken.tt`, Zeile 2 und Spalte 10. Die Kategorie **Custom Tool** des Bereichs **Ausgabe** hatte dieselbe Meldung, nach der Zeile „Custom tool 'TextTemplatingFileGenerator' failed for“ und dem Pfad der Vorlage.

Lag der Fehler in einer eingebundenen Datei (`<#@ include file="Common.ttinclude" #>`), nannte der Eintrag `Common.ttinclude` und die Zeile in dieser Datei. Nachdem ich den Fehler behoben und die Vorlage erneut gespeichert hatte, verschwand der Eintrag, und die Ausgabedatei wurde geschrieben.

## Nicht ausprobiert {#not-tried}

- Windows und Linux.
- Die Vorlage **Text Template (.tt)** des Fensters „Neues Element“ und die Kontextmenübefehle des Bereichs „Projekte“ für eine Vorlage.
- Vorlagen in Visual Basic und die Direktiven `assembly` und `parameter`.
- Eine Vorlage in einem anderen Projekt als einer Console App.
