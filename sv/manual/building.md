# Bygga

## Byggkommandon {#build-commands}

| För att göra detta | Kommando | Kortkommando |
|---|---|---|
| Kompilera det som har ändrats | **Bygg > Bygg lösning** | Ctrl+Shift+B (Cmd+Shift+B på macOS) |
| Kompilera allt igen | **Bygg > Bygg om lösning** | Alt+F8 (Option+F8 på macOS) |
| Ta bort byggutdatan | **Bygg > Rensa lösning** | |
| Stoppa ett pågående bygge | **Bygg > Avbryt bygget** | |

**Avbryt bygget** avslutar `dotnet build` och allt som det har startat. Jag har inte provat kommandot för den här sidan.

När ett projekt är markerat har menyn **Bygg** även kommandon för enbart det projektet: Ctrl+B (Cmd+B på macOS) bygger det och Alt+F9 (Option+F9 på macOS) bygger om det.

Bygget använder MSBuild från det .NET SDK som är valt under **Verktyg > Inställningar > Allmänt > .NET SDK**. Om ett projekt har en .NET-version som mål som detta SDK inte stöder väljer du ett annat. I Windows kan du i stället bygga med MSBuild från Visual Studio, se [Build Tools på Windows](installation.md#build-tools).

## Konfigurationer {#configurations}

En lösning har normalt en Debug-konfiguration, som är bäst för att hitta fel, och en Release-konfiguration, som är optimerad. Välj en under **Bygg > Ange konfiguration**, och plattformen under **Bygg > Ange plattform**. För att lägga till eller ändra dem väljer du **Bygg > Redigera konfigurationer/plattformar**.

## Fel och utdata {#errors-and-output}

Panelen **Fellista** listar fel, varningar och meddelanden. Dubbelklicka på en post för att gå till koden. Panelen **Utdata** har byggets fullständiga text; välj kategorin **Bygg** om den visar något annat. Om en panel inte syns öppnar du den med **Visa > Fellista** eller **Visa > Utdata**.

![Panelen Fellista visar ett fel i Program.cs](../../manual/images/error-list.png)

## Paket {#packages}

**Projekt > Hantera paket** hittar, installerar, uppdaterar och tar bort NuGet-paket. Den visar också vilka paket som är föråldrade eller har kända säkerhetsproblem. **Projekt > Återställ paket** laddar ned de paket som projektet redan refererar till; ett bygge gör också detta när det behövs.

Var paketen hämtas från anges under **Verktyg > Inställningar > Pakethantering > Paketkällor**. Se [NuGet-paket](packages.md) för stegen.

## Byggalternativ {#build-options}

**Verktyg > Inställningar > Allmänt > Projekt och lösningar** anger

- hur många projekt som byggs samtidigt;
- hur detaljerat bygget skriver till panelen **Utdata**;
- vad som byggs innan ett program startar;
- om ett bygge stannar efter det första projektet som misslyckas.

En lösning kan innehålla projekt som OpenDevelop inte kunde läsa in. Slutet av byggutdatan namnger dem, eftersom de inte byggdes.

### Alternativ för ett projekt {#project-options}

Alternativen för ett enskilt projekt finns under **Projekt > Projektalternativ**. Två av sidorna:

- **Kompilering**, för C# och F#: kompilatorns alternativ, till exempel villkorliga symboler och optimering. För F# även slutanrop, språkversion, nullbara referenstyper och andra flaggor.
- **Sammansättningsinformation**, för C#: titel, företag, upphovsrätt, versioner och andra uppgifter om programfilen. Om projektet har dessa värden i källkoden säger sidan det och ändrar ingenting.

Alla sidor visar de värden som bygget faktiskt använder, även de från `Directory.Build.props`. När du sparar skrivs bara det som du har ändrat. Jag har inte provat de här sidorna än.

## Om ett bygge inte startar {#if-a-build-does-not-start}

En lösning i Begränsat läge kan inte byggas. Välj **Verktyg > Förtroende för arbetsyta** om du vill lita på dess mapp.
