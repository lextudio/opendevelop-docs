# Uw eerste OpenAvalon-programma {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Deze pagina maakt een klein venster en voert het uit. De stappen zijn gelijk op Windows, macOS en Linux.

U hebt OpenDevelop 6.0.0 of nieuwer en de .NET 10 SDK of een latere nodig; zie [OpenDevelop installeren](../manual/installation.md). De pakketten komen van nuget.org, dus er is niets anders in te stellen. [OpenAvalon](openavalon.md) vertelt wat het framework is.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Uw eerste WPF-programma](../manual/walkthroughs/first-wpf-program.md), [Gegevens tonen in een WPF-venster](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Het project maken {#create-the-project}

1. Kies **Bestand > Nieuw > Oplossing**.
2. Typ `openavalon` in het zoekvak en selecteer de C# **WPF Application** van OpenAvalon.
3. Voer de projectnaam `HelloWpf` in en kies een locatie.
4. Stel de optie **Framework** in op de .NET-versie die u hebt.
5. Kies **Maken**.

## In plaats daarvan een Microsoft WPF-project gebruiken {#switch-to-librewpf}

Het andere sjabloon **WPF Application** maakt een project voor Microsoft WPF, dat alleen op Windows draait. Eén regel verandert dat: klik met de rechtermuisknop op het project in het venster **Projecten**, kies **Projectbestand bewerken** en wijzig de eerste regel van `<Project Sdk="Microsoft.NET.Sdk">` in:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Het getal na de schuine streep is de versie. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) vermeldt nieuwere. [Een programma migreren](migrating.md) vertelt hier meer over.

## Tekst toevoegen {#add-some-text}

Open `MainWindow.xaml` en vervang de laatste regels, vanaf `Title`, door deze:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Bouwen en uitvoeren {#build-and-run}

1. Kies **Bouwen > Oplossing bouwen**. De eerste build downloadt de pakketten, wat een paar minuten kan duren.
2. Selecteer het tabblad **Ontwerp** van `MainWindow.xaml`. Het toont het venster met uw tekst:

   ![De ontwerpweergave toont het venster met de tekst](../../ui-framework/images/first-program.png)

3. Kies **Foutopsporing > Uitvoeren zonder foutopsporing**. Het venster wordt geopend.

Tot de eerste build kan de editor WPF-typen en andere namen als fouten markeren. De build downloadt de pakketten en maakt de ontbrekende code, en dan verdwijnen de markeringen.

## Volgende stappen {#next-steps}

- [Een programma dat u al hebt migreren](migrating.md).
- [Code bewerken](../manual/editor.md) en [Foutopsporing](../manual/debugging.md) werken zoals bij elk ander project.

Ik heb een project van dit sjabloon uitgeprobeerd in een testversie van 6.0.0 op macOS met Apple silicon en .NET 11, via de automatisering van de IDE: het werd in de designer geopend en startte. Ik heb het project op de opdrachtregel gemaakt, niet in het dialoogvenster. Met OpenAvalon 12.0.0-preview.242 heb ik het alleen op macOS gebouwd. Op Windows is een nieuw project gebouwd en gestart met 12.0.0-preview.225. Linux heb ik niet uitgeprobeerd.
