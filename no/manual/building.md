# Bygging

## Byggekommandoer {#build-commands}

| For å gjøre dette | Kommando | Hurtigtast |
|---|---|---|
| Kompilere det som er endret | **Bygg > Bygg løsning** | Ctrl+Shift+B (Cmd+Shift+B på macOS) |
| Kompilere alt på nytt | **Bygg > Bygg løsning på nytt** | Alt+F8 (Option+F8 på macOS) |
| Slette byggeutdataene | **Bygg > Rens løsning** | |
| Stoppe en bygging som pågår | **Bygg > Avbryt bygging** | |

**Avbryt bygging** avslutter `dotnet build` og alt den har startet. Jeg har ikke prøvd kommandoen for denne siden.

Når et prosjekt er merket, har **Bygg**-menyen også kommandoer for bare det prosjektet: Ctrl+B (Cmd+B på macOS) bygger det, og Alt+F9 (Option+F9 på macOS) bygger det på nytt.

Byggingen bruker MSBuild fra den .NET SDK-en som er valgt i **Verktøy > Alternativer > Generelt > .NET SDK**. Hvis et prosjekt er rettet mot en .NET-versjon denne SDK-en ikke støtter, velger du en annen. På Windows kan du i stedet bygge med MSBuild fra Visual Studio, se [Build Tools på Windows](installation.md#build-tools).

## Konfigurasjoner {#configurations}

En løsning har vanligvis en Debug-konfigurasjon, som er best til å finne feil, og en Release-konfigurasjon, som er optimalisert. Velg en i **Bygg > Angi konfigurasjon**, og plattformen i **Bygg > Angi plattform**. Vil du legge til eller endre dem, velger du **Bygg > Rediger konfigurasjoner/plattformer**.

## Feil og utdata {#errors-and-output}

Panelet **Feilliste** lister opp feil, advarsler og meldinger. Dobbeltklikk på en oppføring for å gå til koden. Panelet **Utdata** har hele teksten fra byggingen; velg kategorien **Bygg** hvis det viser noe annet. Hvis et panel ikke er synlig, åpner du det med **Vis > Feilliste** eller **Vis > Utdata**.

![Panelet Feilliste viser en feil i Program.cs](../../manual/images/error-list.png)

## Pakker {#packages}

**Prosjekt > Administrer pakker** finner, installerer, oppdaterer og fjerner NuGet-pakker. Det viser også hvilke pakker som er foreldet eller har kjente sårbarheter. **Prosjekt > Gjenopprett pakker** laster ned pakkene prosjektet allerede refererer til; en bygging gjør også dette når det trengs.

Hvor pakkene kommer fra, angis i **Verktøy > Alternativer > Pakkehåndtering > Pakkekilder**. Se [NuGet-pakker](packages.md) for trinnene.

## Byggealternativer {#build-options}

**Verktøy > Alternativer > Generelt > Prosjekter og løsninger** angir

- hvor mange prosjekter som bygges samtidig;
- hvor mange detaljer byggingen skriver til panelet **Utdata**;
- hva som bygges før et program starter;
- om en bygging stopper etter det første prosjektet som mislykkes.

En løsning kan inneholde prosjekter som OpenDevelop ikke kunne laste inn. Slutten av byggeutdataene navngir dem, fordi de ikke ble bygget.

### Alternativer for et prosjekt {#project-options}

Alternativene for et enkelt prosjekt finnes i **Prosjekt > Prosjektalternativer**. To av sidene:

- **Kompilering**, for C# og F#: alternativene til kompilatoren, for eksempel betingede symboler og optimalisering. For F# også halekall, språkversjonen, nullbare referansetyper og andre flagg.
- **Samlingsinformasjon**, for C#: tittelen, firmaet, opphavsretten, versjonene og de andre opplysningene i programfilen. Hvis prosjektet har disse verdiene i kildekoden, sier siden det og endrer ingenting.

Alle sider viser verdiene byggingen virkelig bruker, også de fra `Directory.Build.props`. Lagring skriver bare det du har endret. Jeg har ikke prøvd disse sidene ennå.

## Hvis en bygging ikke starter {#if-a-build-does-not-start}

En løsning i begrenset modus kan ikke bygges. Velg **Verktøy > Arbeidsområdetillit** hvis du vil klarere mappen.
