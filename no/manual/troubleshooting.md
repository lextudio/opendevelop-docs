# Problemløsing

Finn symptomet, og følg lenken. Hver oppføring beskriver noe som skjer i OpenDevelop slik det er i dag.

## Byggingen starter ikke, eller den mislykkes med en gang {#the-build-does-not-start-or-it-fails-at-once}

- **Løsningen er i begrenset modus.** En løsning som OpenDevelop ikke stoler på, kan leses og redigeres, men ikke bygges, kjøres, feilsøkes eller testes. Velg **Verktøy > Arbeidsområdetillit** for å stole på mappen. Se [Ditt første prosjekt](first-project.md#open-a-project-you-already-have).
- **Prosjektet trenger en nyere .NET.** Byggingen bruker SDK-en som er valgt i **Verktøy > Alternativer > Generelt > .NET SDK**. Hvis prosjektet har en .NET-versjon som mål som denne SDK-en ikke støtter, velger du en annen SDK, eller du velger **Legg til egendefinert bane** for en SDK i en mappe. Se [Installere OpenDevelop](installation.md#choose-the-net-sdk) og [Bygging](building.md).
- **Prosjektfilen er av den gamle typen.** OpenDevelop støtter bare prosjekter i SDK-stil. Se [hvordan du kjenner igjen og konverterer et gammelt prosjekt](projects.md#sdk-style).

## Byggingen stopper med MSB3086 og al.exe {#al-exe}

På Windows kan et prosjekt med ressurser på et andre språk, for eksempel `Strings.de.resx`, stoppe med `MSB3086: Task could not find al.exe` når det bygges med [MSBuild fra Visual Studio](installation.md#build-tools). Verktøyet `al.exe` hører til .NET Framework SDK-verktøyene. Det samme skjer med MSBuild utenfor OpenDevelop. Gjør ett av følgende:

- Installer .NET Framework SDK-verktøyene med Visual Studio Installer.
- Legg til dette i prosjektfilen. Da skriver .NET SDK disse filene selv, uten `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Den første byggingen tar lang tid {#the-first-build-takes-a-long-time}

Den første byggingen av et prosjekt laster ned NuGet-pakkene, noe som kan ta noen minutter. Et prosjekt som bruker OpenAvalon, laster også ned det. Senere bygginger er raske. Se [Bygging](building.md#packages).

## Redigeringsprogrammet markerer feil som byggingen ikke har {#the-editor-marks-errors-that-the-build-does-not-have}

Før den første byggingen kan redigeringsprogrammet markere typer og andre navn som det ikke finner ennå. Byggingen laster ned pakkene og lager koden som mangler, og da forsvinner markeringene. Bygg løsningen. Se [Ditt første OpenAvalon-program](../ui-framework/first-program.md).

## Designvisningen er tom eller sier at den ikke kan tegne {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Et program som aldri er bygd, har ingenting å vise.** Bygg løsningen først. Se [Visuelle designere](designers.md).
- **På macOS og Linux kan et program som bruker Microsoft WPF, ikke tegnes.** Designvisningen sier fra om det. Endre prosjektet til OpenAvalon. Se [Overføre et WPF- eller Windows Forms-program](../ui-framework/migrating.md).
- **Prosjektet bruker en nyere OpenAvalon enn utviklingsmiljøet.** Designvisningen ber deg da om å oppdatere OpenDevelop. Du kan fortsatt bygge og kjøre programmet. Se [Oppdateringer](installation.md#updates).
- **Et Windows-skjema viser bokser i stedet for kontrollene.** På en treg datamaskin kan det første skjemaet som du åpner etter at utviklingsmiljøet har startet, forbli en trådramme, i et prosjekt som bruker OpenAvalon. Designvisningen tegner skjemaet av seg selv når bildet er klart. Koden din påvirkes ikke.

## En meldingsboks blir stående på skjermen i Linux {#message-box-stays}

Med X11 kan en meldingsboks over en dialogboks bli stående synlig etter at du har valgt **OK**, til det neste vinduet åpnes. Den gjør ikke noe lenger, og ingenting går tapt. Dette er en kjent begrensning i OpenDevelop 6.0.1.

## Vinduer flimrer eller forblir svarte i Linux med Wayland {#wayland}

Fra 6.0.1 vises vinduer på en ny måte på Wayland, testet bare på GNOME med Mesa-driverne. Hvis vinduer flimrer, forblir svarte eller slutter å oppdatere seg, starter du OpenDevelop slik og [forteller oss](https://github.com/lextudio/OpenDevelop/issues) hvilken driver og hvilket skrivebordsmiljø du har:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Med Wayland henter ikke knappen **Levende visuelt tre** på Hot Reload-merket OpenDevelop fram. Bytt til vinduet selv.

## En meny eller tast oppfører seg merkelig på GNOME {#gnome}

- En åpen meny blir stående åpen etter et klikk på skrivebordet. Trykk på Escape for å lukke den.
- GNOME bruker Ctrl+Alt+F10 selv. Velg en annen tast for **Tving kjøring til markør** i **Verktøy > Alternativer > Generelt > Tastatur**.

## Panelet Enhetstester viser ingen tester eller kan ikke kjøre dem {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panelet kjører tester bare gjennom Microsoft.Testing.Platform. Et prosjekt laget fra malen for xUnit, MSTest eller NUnit i .NET 10 bruker den eldre VSTest-kjøreren. Se [Bruke Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## Et stoppunkt treffes aldri {#a-breakpoint-is-never-hit}

Bygg konfigurasjonen Debug, og bygg på nytt hvis koden er endret siden forrige bygging. Se [Feilsøking](debugging.md#if-a-breakpoint-is-not-hit).

## Ingen forslag eller ingen farger i en fil {#no-suggestions-or-no-colors-in-a-file}

Språket i en fil gjenkjennes på filtypen. Kontroller den først. En løsning i begrenset modus har bare enkel fargelegging. Se [Skrifter, farger og temaer](appearance.md) og [HTML IntelliSense](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Står du fortsatt fast? {#still-stuck}

Opprett en sak på [GitHub](https://github.com/lextudio/OpenDevelop/issues). Oppgi hvilken versjon du bruker, fra **Hjelp > Om**, hvilket operativsystem, og hva du gjorde. Spørsmål og ideer er også velkomne der.
