# Tillegg

Tillegg tilfører funksjoner i OpenDevelop, for eksempel en designer eller et språk. OpenDevelop følger med mange. **Tilleggsadministrasjon** installerer flere, og kan også oppdatere og fjerne dem.

Åpne den med **Verktøy > Tilleggsadministrasjon**.

![Tilleggsadministrasjon](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Publiser et tillegg](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Listene {#the-lists}

Administrasjonsvinduet har tre lister:

- **Installerte** viser tilleggene du har installert. Velg **Vis forhåndsinstallerte tillegg** for også å se dem som følger med OpenDevelop.
- **Tilgjengelige** viser tillegg du kan installere.
- **Oppdateringer** viser nyere versjoner av tilleggene du har.

Skriv i boksen **Søk** for å begrense en liste.

## Installere et tillegg {#install-an-addin}

Velg et tillegg i **Tilgjengelige** og velg **Installer**. For å installere et tillegg fra en fil velger du **Installer fra arkiv** og velger `.odaddin`- eller `.addin`-filen. Når du åpner en `.odaddin`-fil med **Fil > Åpne > Fil**, spør OpenDevelop også om den skal installeres; det har jeg ikke prøvd. En endring trer i kraft etter at du har startet OpenDevelop på nytt. Et tillegg slås av med **Deaktiver** og fjernes med **Avinstaller**.

## Hvor tilleggene kommer fra {#where-addins-come-from}

Administrasjonsvinduet lister opp tilleggene som er utgitt på GitHub av repositorier du klarerer. OpenDevelop 6.0 klarerer `lextudio/opendevelop-addins` fra starten av. Legg til andre i **Verktøy > Alternativer > Tillegg > Klarerte repositorier**, som `owner/repository`. **Verktøy > Alternativer > Tillegg > Generelt** har alternativet for å se etter oppdateringer automatisk.

Et tillegg kjører inne i OpenDevelop med alle rettighetene dine, så det kan gjøre alt du kan. Klarer bare repositorier der du kjenner forfatterne.

Et tillegg som ikke støtter systemet ditt, avvises når du installerer det, med en melding som navngir de støttede systemene.

## Tillegg fra repositoriet opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Repositoriet `lextudio/opendevelop-addins` publiserer tilleggene som ikke leveres i OpenDevelop-pakken, for eksempel en HTTP-klient, en profiler, kodedekning, C++-prosjekter og Workflow Designer. De er mindre stabile og får mindre støtte enn tilleggene som følger med OpenDevelop. [Ekstra tillegg (forhåndsversjon)](extra-addins.md) lister dem opp og sier hva som ble sett da de ble prøvd.

## Skrive ditt eget {#write-your-own}

Se [utvidbarhetsveiledningen](../extensibility/README.md).
