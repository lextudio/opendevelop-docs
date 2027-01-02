# Google Cloud

Google Cloud-tillegget viser tilstanden til Google Clouds kommandolinjeverktøy (`gcloud`), lister opp Cloud Run-tjenestene dine og loggene deres, og distribuerer et prosjekt til Cloud Run. Det er et grensesnitt for `gcloud`: Det inneholder det ikke, og det spør aldri om og lagrer aldri passord eller tokener.

> **Nytt og i forhåndsversjon.** Tillegget er en del av utgivelsen `v6.0.2` av [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) og virker med OpenDevelop 6.0.0 og nyere. Installer det fra **Tilleggsadministrasjon**, slik [Ekstra tillegg](extra-addins.md) beskriver.

## Hva du trenger først {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Tillegget leter etter `gcloud` i `PATH` og i de vanlige installasjonsmappene.
- Et Google Cloud-prosjekt med fakturering slått på, for å liste opp eller distribuere tjenester. Cloud Run er en tjeneste du betaler for, også når bruken holder seg innenfor gratiskvoten.
- For distribusjon trenger du **Cloud Run Admin API** aktivert i det prosjektet, og et prosjekt du har åpnet som en klarert mappe.

## Fortelle OpenDevelop hvor gcloud ligger {#tell-opendevelop-where-gcloud-is}

Hvis `gcloud` er installert et sted tillegget ikke leter, velger du det under **Verktøy > Alternativer > Verktøy > Google Cloud**. Siden viser hva det automatiske søket finner. La boksen stå tom for å bruke det. En fil du velger, brukes alene: Hvis den ikke finnes, sier Google Cloud-vinduet fra i stedet for å bruke en annen `gcloud`.

## Se på tjenestene dine {#look-at-your-services}

Med OpenDevelop 6.0.2 og tidligere kan vinduet vise et gammelt tips når du åpner det for første gang. OpenDevelop 6.0.3 retter dette.

1. Velg **Verktøy > Google Cloud**. Vinduet viser versjonen av `gcloud`, kontoen, prosjektet, regionen og om Application Default Credentials finnes.
2. Hvis det ikke finnes noen konto, velger du **Logg på (gcloud)**. Det kjører `gcloud auth login` i panelet **Terminal**, og du logger på i nettleseren slik `gcloud` ber om.
3. Listen viser Cloud Run-tjenestene i prosjektet. Merk en for å se URL-adressen, beredskapen og den nyeste revisjonen, og bruk **Logger** til å skrive ut de nyeste logglinjene i vinduet **Utdata**, eller **Kopier URL-adressen**.

Når `gcloud` rapporterer en feil, for eksempel en manglende tillatelse eller et API som ikke er aktivert, viser vinduet meldingen nederst.

## Distribuere et prosjekt {#deploy-a-project}

Merk et prosjekt i panelet **Prosjekter** og velg **Verktøy > Distribuer til Cloud Run**. Tillegget spør om et tjenestenavn og en region, viser den nøyaktige kommandoen `gcloud run deploy` og kjører den i panelet **Terminal** etter at du har bekreftet. Svar på spørsmålene fra `gcloud` selv der, for eksempel om uautentiserte forespørsler skal tillates. Tillegget ser ikke resultatet: Velg **Oppdater** i Google Cloud-vinduet etterpå.

Det finnes også en prosjektmal **Cloud Run Web** for et minimalt API i ASP.NET Core som lytter på porten Cloud Run oppgir.

## Hva som ble prøvd {#what-was-tried}

Vinduet, tjenestelisten, loggene og feillinjen ble prøvd i OpenDevelop 6.0 på macOS med en erstatning for `gcloud` som gir faste svar. Tolkingen av de virkelige utdataene fra `gcloud` 596.0.0 ble kontrollert mot en virkelig `gcloud`, logget på et prosjekt, og en virkelig Cloud Run-tjeneste ble listet opp og loggene lest med de samme kommandoene. **Distribuer til Cloud Run** ble ikke kjørt mot Google Cloud fra IDE-en. Windows og Linux ble ikke prøvd.
