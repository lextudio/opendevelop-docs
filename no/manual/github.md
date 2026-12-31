# GitHub

OpenDevelop kan vise repositoriene dine på GitHub, og klone og åpne et av dem. Denne siden handler om skrivebordsversjonen. [Webversjonen](web.md#git) logger på annerledes.

Du trenger ingen konto på GitHub for å bruke OpenDevelop, og det ber deg aldri om å logge på av seg selv.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Arbeid med GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Hva en pålogging gir {#what-a-sign-in-adds}

| For å gjøre dette | Uten pålogging | Logget på |
|---|---|---|
| Opprette, redigere, bygge og feilsøke prosjekter | Ja | Ja |
| Klone offentlige repositorier | Ja | Ja |
| Se og søke i repositoriene dine | Nei | Ja |
| Klone private repositorier | Hvis Git kan logge på | Ja |
| Pushe endringer til GitHub | Hvis Git kan logge på | Hvis Git kan logge på |

Påloggingen er for listen og for kloning. Når du puller eller pusher senere, bruker `git` sin egen pålogging, som i en terminal.

## Klone og åpne et repositorium {#clone-and-open-a-repository}

Du trenger `git` på datamaskinen din.

1. Velg **Fil > Åpne GitHub-repositorium**, eller knappen på startsiden.
2. Velg et av repositoriene dine. **Søk i repositorier** og listen over eiere gjør listen kortere. For et annet repositorium skriver du `owner/name` eller adressen på github.com i **Repositorium**.
3. Velg en annen **gren** eller **Mappe** hvis du vil.
4. Velg **Klon**.

**Avbryt** stopper en kloning som pågår, og fjerner den nye mappen.

OpenDevelop henter også undermodulene. Deretter åpner det løsningen, eller ellers et prosjekt eller `README.md`. Hvis repositoriet allerede ligger i mappen, er knappen **Åpne**.

En mappe som er ny for OpenDevelop, kan først be om [din tillit](workspace-trust.md).

## Logge på {#sign-in}

1. Velg **Logg på** helt til høyre på menyraden. En tabell viser hva påloggingen gir.
2. Velg **Logg på** der. OpenDevelop viser en kode.
3. Velg **Kopier koden og åpne GitHub**. Nettleseren din åpnes.
4. Skriv inn koden på GitHub, og tillat appen **OpenDevelop Desktop**. Den kan bare lese repositoriene dine. Webversjonen bruker en annen app.

Bildet og navnet ditt erstatter da **Logg på**. Skriv bare inn en kode som OpenDevelop viser deg, aldri en kode noen sender deg.

OpenDevelop får aldri passordet ditt. Det oppbevarer påloggingen i lageret for hemmeligheter i systemet ditt, så du forblir logget på etter en omstart:

| System | Lager |
|---|---|
| Windows | Credential Manager |
| macOS | Nøkkelring |
| Linux | Nøkkelringen i skrivebordsmiljøet, gjennom programmet `secret-tool`. Uten det programmet tar påloggingen slutt med OpenDevelop |

## Hvis et privat repositorium mangler {#if-a-private-repository-is-missing}

OpenDevelop ser bare de private repositoriene du har gitt appen tilgang til:

1. Klikk på navnet ditt på menyraden og velg **Administrer tilgang til repositorier**.
2. På GitHub velger du kontoen eller organisasjonen, og deretter repositoriene. En organisasjon må kanskje godkjenne dette.
3. Gå tilbake til **Åpne GitHub-repositorium** og velg **Oppdater**.

## Logge av {#sign-out}

Klikk på navnet ditt og velg **Logg av**. Det sletter påloggingen fra datamaskinen din. Vil du også trekke tilbake tillatelsen, fjerner du **OpenDevelop Desktop** i [innstillingene dine på GitHub](https://github.com/settings/apps/authorizations).

Denne siden er skrevet ut fra kildekoden. Ingen har logget på med en virkelig konto i skrivebordsversjonen ennå, og jeg har heller ikke prøvd de andre trinnene.
