# Ditt første OpenAvalon-program {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Denne siden lager et lite vindu og kjører det. Trinnene er de samme på Windows, macOS og Linux.

Du trenger OpenDevelop 6.0.0 eller nyere og .NET 10 SDK eller en senere; se [Installere OpenDevelop](../manual/installation.md). Pakkene kommer fra nuget.org, så det er ingenting annet å sette opp. [OpenAvalon](openavalon.md) sier hva rammeverket er.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](../manual/walkthroughs/first-wpf-program.md), [Show data in a WPF window](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Opprette prosjektet {#create-the-project}

1. Velg **Fil > Ny > Løsning**.
2. Skriv `openavalon` i søkeboksen og velg **WPF Application** for C# fra OpenAvalon.
3. Skriv inn prosjektnavnet `HelloWpf` og velg en plassering.
4. Sett alternativet **Framework** til .NET-versjonen du har.
5. Velg **Opprett**.

## Bruke et Microsoft WPF-prosjekt i stedet {#switch-to-librewpf}

Den andre malen **WPF Application** lager et prosjekt for Microsofts WPF, som bare kjører på Windows. Én linje endrer det: Høyreklikk på prosjektet i panelet **Prosjekter**, velg **Rediger prosjektfil** og endre den første linjen fra `<Project Sdk="Microsoft.NET.Sdk">` til:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Tallet etter skråstreken er versjonen. [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk) lister opp nyere. [Migrere et program](migrating.md) har mer om dette.

## Legge til litt tekst {#add-some-text}

Åpne `MainWindow.xaml` og erstatt de siste linjene i den, fra `Title` og ut, med disse:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Bygge og kjøre {#build-and-run}

1. Velg **Bygg > Bygg løsning**. Den første byggingen laster ned pakkene, noe som kan ta noen minutter.
2. Velg fanen **Design** i `MainWindow.xaml`. Den viser vinduet med teksten din:

   ![Designvisningen viser vinduet med teksten](../../ui-framework/images/first-program.png)

3. Velg **Feilsøking > Kjør uten feilsøker**. Vinduet åpnes.

Fram til den første byggingen kan redigeringsprogrammet merke WPF-typer og andre navn som feil. Byggingen laster ned pakkene og lager den manglende koden, og deretter forsvinner merkene.

## Neste trinn {#next-steps}

- [Migrere et program du allerede har](migrating.md).
- [Redigere kode](../manual/editor.md) og [Feilsøking](../manual/debugging.md) virker som for alle andre prosjekter.

Jeg prøvde et prosjekt fra denne malen i en testversjon av 6.0.0 på macOS med Apple silicon og .NET 11, gjennom automatiseringen i IDE-en: Det åpnet seg i designeren og startet. Jeg laget prosjektet på kommandolinjen, ikke i dialogboksen. Med OpenAvalon 12.0.0-preview.242 bare bygget jeg det på macOS. På Windows ble et nytt prosjekt bygget og startet med 12.0.0-preview.225. Jeg prøvde ikke Linux.
