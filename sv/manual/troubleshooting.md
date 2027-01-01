# Problemlösning

Hitta symptomet och följ sedan länken. Varje post beskriver något som händer i OpenDevelop så som det är i dag.

## Bygget startar inte, eller misslyckas direkt {#the-build-does-not-start-or-it-fails-at-once}

- **Lösningen är i begränsat läge.** En lösning som OpenDevelop inte litar på kan läsas och redigeras, men inte byggas, köras, felsökas eller testas. Välj **Verktyg > Förtroende för arbetsyta** för att lita på dess mapp. Se [Ditt första projekt](first-project.md#open-a-project-you-already-have).
- **Projektet behöver en nyare .NET.** Bygget använder den SDK som är vald i **Verktyg > Inställningar > Allmänt > .NET SDK**. Om projektet har en .NET-version som mål som den här SDK:n inte stöder väljer du en annan SDK, eller väljer **Lägg till anpassad sökväg** för en som finns i en mapp. Se [Installera OpenDevelop](installation.md#choose-the-net-sdk) och [Bygga](building.md).
- **Projektfilen är gammal.** OpenDevelop stöder endast projekt i SDK-stil. Se [hur du känner igen och konverterar ett gammalt projekt](projects.md#sdk-style).

## Bygget stannar med MSB3086 och al.exe {#al-exe}

I Windows kan ett projekt med resurser på ett andra språk, till exempel `Strings.de.resx`, stanna med `MSB3086: Task could not find al.exe` när det byggs med [MSBuild i Visual Studio](installation.md#build-tools). Verktyget `al.exe` hör till .NET Framework SDK-verktygen. Samma sak händer med MSBuild utanför OpenDevelop. Gör något av följande:

- Installera .NET Framework SDK-verktygen med Visual Studio Installer.
- Lägg till detta i projektfilen. Då skriver .NET SDK filerna själv, utan `al.exe`:

  ```xml
  <PropertyGroup>
    <GenerateSatelliteAssembliesForCore>true</GenerateSatelliteAssembliesForCore>
  </PropertyGroup>
  ```

## Det första bygget tar lång tid {#the-first-build-takes-a-long-time}

Det första bygget av ett projekt laddar ned dess NuGet-paket, vilket kan ta några minuter. Ett projekt som använder OpenAvalon laddar ned även det. Senare byggen är snabba. Se [Bygga](building.md#packages).

## Redigeraren markerar fel som bygget inte har {#the-editor-marks-errors-that-the-build-does-not-have}

Före det första bygget kan redigeraren markera typer och andra namn som den inte hittar än. Bygget laddar ned paketen och skapar koden som saknas, och sedan försvinner markeringarna. Bygg lösningen. Se [Ditt första OpenAvalon-program](../ui-framework/first-program.md).

## Designvyn är tom eller visar att den inte kan rita {#the-design-view-is-empty-or-says-it-cannot-draw}

- **Ett program som aldrig har byggts har inget att visa.** Bygg lösningen först. Se [Visuella designers](designers.md).
- **På macOS och Linux kan ett program som använder Microsoft WPF inte ritas.** Designvyn visar det. Ändra projektet till OpenAvalon. Se [Migrera ett WPF- eller Windows Forms-program](../ui-framework/migrating.md).
- **Projektet använder en nyare OpenAvalon än utvecklingsmiljön.** Designvyn ber dig då att uppdatera OpenDevelop. Det går fortfarande att bygga och köra programmet. Se [Uppdateringar](installation.md#updates).
- **Ett Windows Forms-formulär visar rutor i stället för sina kontroller.** På en långsam dator kan det första formuläret som du öppnar efter att utvecklingsmiljön har startat förbli en trådmodell, i ett projekt som använder OpenAvalon. Designvyn ritar formuläret av sig själv när dess bild är klar. Din kod påverkas inte.

## En meddelanderuta blir kvar på skärmen i Linux {#message-box-stays}

Med X11 kan en meddelanderuta ovanpå en dialogruta förbli synlig när du har valt **OK**, tills nästa fönster öppnas. Den gör ingenting längre och inget går förlorat. Det är en känd begränsning i OpenDevelop 6.0.1.

## Fönster flimrar eller förblir svarta på Linux med Wayland {#wayland}

Från 6.0.1 visas fönster på ett nytt sätt på Wayland, testat endast på GNOME med Mesa-drivrutinerna. Om fönster flimrar, förblir svarta eller slutar uppdateras, starta OpenDevelop så här och [berätta för oss](https://github.com/lextudio/OpenDevelop/issues) vilken drivrutin och skrivbordsmiljö du har:

```bash
PROGPU_WPF_WAYLAND_PRESENT=fifo ./OpenDevelop
```

Med Wayland tar knappen **Levande visuellt träd** på Hot Reload-märket inte fram OpenDevelop. Växla själv till dess fönster.

## En meny eller tangent beter sig konstigt på GNOME {#gnome}

- En öppen meny förblir öppen efter ett klick på skrivbordet. Tryck på Escape för att stänga den.
- GNOME använder själv Ctrl+Alt+F10. För **Framtvinga körning till markören** väljer du en annan tangent i **Verktyg > Inställningar > Allmänt > Tangentbord**.

## Panelen Enhetstester visar inga tester, eller kan inte köra dem {#the-unit-tests-pad-shows-no-tests-or-cannot-run-them}

Panelen kör tester endast med Microsoft.Testing.Platform. Ett projekt som har skapats från .NET 10-mallen för xUnit, MSTest eller NUnit använder den äldre testköraren VSTest. Se [Använd Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform).

## En brytpunkt nås aldrig {#a-breakpoint-is-never-hit}

Bygg konfigurationen Debug, och bygg igen om koden har ändrats sedan det senaste bygget. Se [Felsökning](debugging.md#if-a-breakpoint-is-not-hit).

## Inga förslag, eller inga färger, i en fil {#no-suggestions-or-no-colors-in-a-file}

En fils språk identifieras med filnamnstillägget. Kontrollera det först. En lösning i begränsat läge har endast enkel färgning. Se [Teckensnitt, färger och teman](appearance.md) och [IntelliSense för HTML](html-intellisense.md).

<a id="known-problems-in-60-rc2"></a>

## Kommer du fortfarande inte vidare? {#still-stuck}

Öppna ett ärende på [GitHub](https://github.com/lextudio/OpenDevelop/issues). Ange vilken version du använder, från **Hjälp > Om**, vilket operativsystem och vad du gjorde. Frågor och idéer är också välkomna där.
