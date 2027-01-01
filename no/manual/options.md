# Vinduet Alternativer

**Verktøy > Alternativer** åpner vinduet med innstillingene til OpenDevelop. Et tre til venstre lister opp sidene, gruppert i kategorier, og siden du velger, vises til høyre. I denne brukerhåndboken betyr **Verktøy > Alternativer > Tekstredigeringsprogram > Generelt**: Åpne vinduet, velg **Tekstredigeringsprogram** og deretter **Generelt**.

Hvilke sider du ser, avhenger av systemet ditt og av [tilleggene](addins.md) du har. **macOS-vindu** finnes for eksempel bare på macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Bli kjent med OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Generelt {#general}

| Side | Hva den angir |
|---|---|
| **UI-språk** | Språket i menyene og vinduene. Fra 6.0.1 har hvert språk sitt eget navn i listen. Fra 6.0.2 gir en [knapp på menyraden](installation.md#language-of-the-ide) det samme valget. |
| **Utseende** | Den visuelle stilen, statuslinjen og verktøylinjene og hvor dokumentfanene er. |
| **IDE-tema** | Det lyse, mørke eller blå temaet for vinduene. Se [Skrifter, farger og temaer](appearance.md). |
| **Tastatur** | Hurtigtastene, og fra 6.0.1 tastoppsettet. Se [Hurtigtaster](shortcuts.md). |
| **Prosjekter og løsninger** | Hvordan prosjekter bygges. Se [Bygging](building.md#build-options). |
| **.NET SDK** | SDK-en som bygger, feilsøker og tester prosjektene dine. Se [Installere OpenDevelop](installation.md#choose-the-net-sdk). |
| **Åpne/lagre** | Innlasting av brukerdata, oppdaging av endringer gjort utenfor IDE-en, standard filkoding og om slettede filer går til [papirkurven](projects.md#delete). |
| **Utdatavindu** | Formatet, tekstbrytingen og skriften i panelet **Utdata**. |
| **Oppgaveliste** | Kommentartaggene som panelet **Oppgaveliste** samler. |
| **Oppdateringer** | Se etter nyere versjoner. Se [Installere OpenDevelop](installation.md#updates). |

Et nytt **UI-språk** gjelder uten omstart for menylinjen, paneltitlene, statuslinjen, assemblyutforskeren og panelet **Chat**. Jeg byttet mellom engelsk, forenklet kinesisk og japansk på macOS. Noen få tekster beholder det gamle språket til du starter på nytt, for eksempel meldingen om begrenset modus som allerede vises på statuslinjen, og totalen i panelet **Enhetstester**.

**macOS-vindu** og **Terminal** er beskrevet i [Skrifter, farger og temaer](appearance.md). Kategorien har også **Forhåndsfunksjoner**.

## Koding {#coding}

**Kodegenerering**, **Rediger standardtopptekster** og **Kodemaler**. Malene er beskrevet i [Redigere kode](editor.md#code-templates).

## Tekstredigeringsprogram {#text-editor}

**Kodefullføring**, **Generelt**, **Markører og linjaler** og **Virkemåte** er beskrevet i [Redigere kode](editor.md#display-options). **Syntakstema** og **Utheving** er beskrevet i [Skrifter, farger og temaer](appearance.md). Kategorien har også **Skrifter og farger**, **XML-alternativer**, **XML-skjemaer** og **WPF-editor**.

## Verktøy {#tools}

**iOS-signering**, **Android-signering** og **Windows-signering** holder på teamene, nøklene og sertifikatene dine. Se [Publisere et program](publishing.md#signing) og [Signere en iOS-app](ios-apps.md#sign-the-app).

**Eksterne verktøy** lister opp programmer du starter fra OpenDevelop. **Tjenestereferanser** angir banen til verktøyet som oppretter tjenestereferanser. **Enhetstester** har alternativene for [panelet Enhetstester](unit-testing.md).

## Pakkehåndtering {#package-management}

**Generelt** og **Pakkekilder**. Se [Bygging](building.md#packages).

## Tillegg {#addins}

**Generelt** og **Klarerte repositorier**. Se [Tillegg](addins.md).

## Feilsøking {#debugging}

**Generelt** kan utføre endringer med Hot Reload hver gang du lagrer; se [Feilsøking](debugging.md#change-code-while-it-runs). Kategorien har også **Symboler**.

## Designere og versjonskontroll {#designers-and-version-control}

**Windows Forms-designer** har sidene **Generelt**, **Alternativer for rutenett** og **Lokaliseringsmodell**. **Designflate** har alternativene for WPF-designeren, og **Git AddIn** alternativene for Git-kommandoene. Se [Visuelle designere](designers.md) og [Git](git.md).
