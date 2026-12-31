# Lese en assembly uten kildekoden {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

OpenDevelop viser et kompilert .NET-program eller -bibliotek som C#-kode. Bruk det til å se hvordan et bibliotek du bruker, virker, eller til å se inn i et program du har bygget. Dekompilatoren er motoren fra [ILSpy](https://github.com/icsharpcode/ILSpy).

En assembly åpnes som et skrivebeskyttet prosjekt i panelet **Prosjekter**. Panelet **Samlinger** fra tidligere versjoner er borte. Om flere funksjoner i dekompilatoren, for eksempel **Analyser**, metadatatabeller og sammenligning, se [Bruke OpenDevelop som erstatning for ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Se inn i kode uten kildekoden](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Åpne en assembly {#open-an-assembly}

1. Velg **Fil > Åpne > Samling**.
2. Velg én eller flere `.dll`- eller `.exe`-filer, en NuGet-pakke (`.nupkg`) eller et program som ble publisert som én enkelt fil.

Du trenger ingen løsning til dette. Hvis en er åpen, vises assemblyen ved siden av prosjektene i den.

En pakke kan inneholde det samme biblioteket for flere versjoner av .NET. OpenDevelop spør da hvilke **samlinger som skal åpnes**, og den for nyeste .NET er allerede merket. Hvis du åpner to av dem, har begge samme navn i panelet **Prosjekter**; de første linjene i hver fil sier hvilken den kommer fra.

### Andre veier inn {#other-ways-in}

- **Fil > Åpne > Åpne fra kjørende prosess** lister opp .NET-programmene som kjører under kontoen din. Velg ett for å se assemblyene i det, og legg så til dem du vil ha, eller velg **Legg til inngangssamling**.
- **Fil > Åpne > Åpne samling fra GAC** finnes bare på Windows.
- **Gå til definisjon** på en type eller et medlem i et bibliotek åpner koden når det ikke finnes kildekode.
- Mens du feilsøker, åpner du en ramme som ikke har kildekode. Se [Feilsøk kode uten kildekode](debugging.md#decompiled-code).

Assemblyene du åpnet selv, åpnes igjen ved neste oppstart. De OpenDevelop åpnet for en definisjon, gjør det ikke. For å lukke en høyreklikker du på den i panelet **Prosjekter** og velger **Lukk**.

## Finne en type eller et medlem {#find-a-type}

Utvid assemblyen i panelet **Prosjekter** for å se navneområdene. Utvid et navneområde for å se typene, og en type for å se medlemmene. En type har også **Basistyper** og, hvis andre typer kan arve fra den, **Avledede typer**.

- Klikk én gang på en type eller et medlem for å se hvilken fil som har koden. Mappen **Source** åpnes, og en ramme merker filen. Det du klikket på, forblir merket, og ingen fil åpnes.
- Dobbeltklikk på en type eller et medlem for å åpne koden på riktig linje.
- Høyreklikk på det og velg **Vis i kildekoden** for å gå til filen i panelet. Den samme menyen har **Analyser**, **Dekompiler til ny fane** og **Lagre kode**.

Mappen **Source** har alle C#-filene i assemblyen, én for hver type, og er lukket til å begynne med. Filen du har i redigeringsprogrammet, er merket der også.

<a id="the-toolbar"></a>

## Lese koden {#read-the-code}

Åpne en type, eller en fil i **Source**. Fanen har en lås og **[dekompilert]** etter navnet. Du kan lese og kopiere koden, men ikke endre den.

De første linjene sier hvor koden kommer fra: assemblyen og versjonen, filen eller pakken, og versjonene av dekompilatormotoren og OpenDevelop. Når assemblyen har en PDB, beholder lokale variabler navnene fra kildekoden.

- **Gå til definisjon** og **Finn referanser** virker som i din egen kode. **Finn referanser** går også mellom koden din og en åpen assembly, i begge retninger.
- **Finn basissymboler** og **Finn avledede symboler** lister opp typene over og under en type.
- **Søk i Microsoft Docs** åpner dokumentasjonen til en .NET-type eller et medlem i nettleseren.
- **Vis IL** åpner [IL-koden](ilspy.md#read-il) for en type eller metode.

Disse elementene er i menyen som et høyreklikk på et navn åpner. Første gang kan menyen mangle **Gå til definisjon**, **Finn referanser** og de to etter dem, fordi OpenDevelop fortsatt slår opp navnet. Åpne menyen på nytt.

## Lagre det som et prosjekt {#save-as-a-project}

Høyreklikk på assemblyen i panelet **Prosjekter**, velg **Lagre som C#-prosjekt** og velg så en mappe. OpenDevelop lager en mappe med navnet på assemblyen i den. Hvis den mappen finnes og ikke er tom, lagres ingenting. For å lagre flere assemblyer sammen merker du dem og velger **Lagre som løsning**.

En melding sier hvor mange deler som ikke kunne dekompileres. Ressurser lagres også, og kompilert XAML blir til `.xaml`-filer igjen.

Den lagrede koden er et utgangspunkt, og det er ikke sikkert at den kan bygges uten endringer. Prosjektet for et .NET Standard-bibliotek kan referere til filer i .NET-kjøretiden på datamaskinen din. Hvis det ikke bygges, erstatter du disse referansene med NuGet-pakkene biblioteket bruker.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Alternativer {#options}

**Verktøy > Alternativer > Dekompilator** angir C#-versjonen og stilen på koden. Etter **OK** dekompileres åpne assemblyer på nytt. Se [alternativene for dekompilatoren](ilspy.md#options).

Fjern merket for **Dekompiler kode uten symboler under feilsøking** hvis du ikke vil ha dekompilert kode under en feilsøkingsøkt.

## Prøvd og ikke prøvd {#tried-and-not-tried}

Jeg prøvde disse trinnene på macOS og Linux med Newtonsoft.Json, Serilog, bibliotekene i .NET og egne programmer, for det meste gjennom automatiseringen i IDE-en. På Windows prøvde utviklerne åpning fra GAC og fra en kjørende prosess.

Jeg prøvde typene og medlemmene i panelet **Prosjekter** med Newtonsoft.Json i en testversjon av 6.0.0 på macOS, gjennom automatiseringen, ikke med en virkelig mus.
