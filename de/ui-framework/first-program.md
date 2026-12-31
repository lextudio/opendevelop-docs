# Ihr erstes OpenAvalon-Programm {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Diese Seite erstellt ein kleines Fenster und führt es aus. Die Schritte sind unter Windows, macOS und Linux gleich.

Sie brauchen OpenDevelop 6.0.0 oder neuer und das .NET 10 SDK oder ein neueres; siehe [OpenDevelop installieren](../manual/installation.md). Die Pakete kommen von nuget.org, es ist also nichts weiter einzurichten. [OpenAvalon](openavalon.md) erklärt, was das Framework ist.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Ihr erstes WPF-Programm](../manual/walkthroughs/first-wpf-program.md), [Daten in einem WPF-Fenster anzeigen](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Das Projekt anlegen {#create-the-project}

1. Wählen Sie **Datei > Neu > Projektmappe**.
2. Geben Sie `openavalon` in das Suchfeld ein und wählen Sie die C#-**WPF Application** von OpenAvalon.
3. Geben Sie den Projektnamen `HelloWpf` ein und wählen Sie einen Speicherort.
4. Stellen Sie die Option **Framework** auf die .NET-Version, die Sie haben.
5. Wählen Sie **Erstellen**.

## Stattdessen ein Microsoft WPF-Projekt verwenden {#switch-to-librewpf}

Die andere Vorlage **WPF Application** erstellt ein Projekt für Microsofts WPF, das nur unter Windows läuft. Eine Zeile ändert das: Klicken Sie im Bereich **Projekte** mit der rechten Maustaste auf das Projekt, wählen Sie **Projektdatei bearbeiten** und ändern Sie die erste Zeile von `<Project Sdk="Microsoft.NET.Sdk">` in:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Die Zahl nach dem Schrägstrich ist die Version. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) listet neuere auf. [Ein Programm migrieren](migrating.md) enthält mehr dazu.

## Etwas Text hinzufügen {#add-some-text}

Öffnen Sie `MainWindow.xaml` und ersetzen Sie die letzten Zeilen, ab `Title`, durch diese:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Erstellen und ausführen {#build-and-run}

1. Wählen Sie **Erstellen > Projektmappe erstellen**. Der erste Build lädt die Pakete herunter, was einige Minuten dauern kann.
2. Wählen Sie die Registerkarte **Entwurf** von `MainWindow.xaml`. Sie zeigt das Fenster mit Ihrem Text:

   ![Die Entwurfsansicht zeigt das Fenster mit seinem Text](../../ui-framework/images/first-program.png)

3. Wählen Sie **Debuggen > Ohne Debugger ausführen**. Das Fenster öffnet sich.

Bis zum ersten Build kann der Editor WPF-Typen und andere Namen als Fehler markieren. Der Build lädt die Pakete herunter und erzeugt den fehlenden Code, und dann verschwinden die Markierungen.

## Nächste Schritte {#next-steps}

- [Ein Programm migrieren, das Sie bereits haben](migrating.md).
- [Code bearbeiten](../manual/editor.md) und [Debuggen](../manual/debugging.md) funktionieren wie bei jedem anderen Projekt.

Ich habe ein Projekt aus dieser Vorlage in einer Testversion von 6.0.0 unter macOS mit Apple Silicon und .NET 11 über die Automatisierung der IDE ausprobiert: Es öffnete sich im Designer und startete. Ich habe das Projekt auf der Befehlszeile erstellt, nicht im Dialog. Mit OpenAvalon 12.0.0-preview.242 habe ich es unter macOS nur erstellt. Unter Windows wurde ein neues Projekt mit 12.0.0-preview.225 erstellt und gestartet. Linux habe ich nicht ausprobiert.
