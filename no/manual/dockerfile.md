# Utheving og fullføring for Dockerfile

Dette er en del av tillegget Container Manager, et av [de ekstra tilleggene](extra-addins.md), og det krever OpenDevelop 6.0.0 eller nyere.

OpenDevelop farger Dockerfiler med tillegget alene. Fullføring, verktøytips ved pekeren, problemer, formatering og disposisjonen trenger en språkserver, som OpenDevelop ikke installerer. Du trenger ikke Docker.

## Hvilke filer {#which-files}

Tillegget tar disse navnene, uansett store og små bokstaver:

- `Dockerfile` og `Dockerfile.*`
- `Containerfile` og `Containerfile.*`
- `*.dockerfile` og `*.containerfile`

En fil med en filtype som hører til et annet språk, blir værende hos det språket. `Dockerfile.cs` er en C#-fil.

## Hva språkserveren gir deg {#what-the-language-server-gives-you}

Med språkserveren har en Dockerfile dette:

- Problemer, i **Feilliste** og som bølgestreker. De forsvinner når teksten er rettet.
- Fullføring, på forespørsel og mens du skriver.
- Informasjon når du peker.
- Gå til definisjon. På `COPY --from=build` går den til trinnet som heter `build`.
- Formatering, som rykker inn fortsettelseslinjer.
- Semantisk farging.
- Panelet **Disposisjon**.
- Gi nytt navn. Sett markøren på navnet til et trinn og trykk på Ctrl+R, eller bruk **Søk**-menyen. Deklarasjonen og bruksstedene, for eksempel `COPY --from=...`, endres sammen. Det nye navnet kan bare inneholde `-` eller `.` hvis det gamle gjør det.
- Hurtigrettinger. Lyspæren ved markøren tilbyr rettingene fra serveren, for eksempel å endre `from` til store bokstaver.

Finn referanser er ikke tilgjengelig, fordi denne serveren ikke tilbyr det.

## Installere språkserveren {#install-the-language-server}

Du trenger to ting:

1. [Node.js](https://nodejs.org).
2. npm-pakken `dockerfile-language-server-nodejs`, der kommandoen er `docker-langserver`. Det er den MIT-lisensierte [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Installer Node.js, og kjør deretter:

```bash
npm install --global dockerfile-language-server-nodejs
```

Deretter åpner du en hvilken som helst Dockerfile på nytt. Du trenger ikke å starte OpenDevelop på nytt.

## Hvor OpenDevelop leter {#where-opendevelop-looks}

OpenDevelop leter etter serveren i denne rekkefølgen og stopper ved det første stedet som har den:

1. Miljøvariabelen `OD_DOCKERFILE_LSP_BIN`, som inneholder den fullstendige banen til serveren. Når den er satt, søkes det ikke noe annet sted.
2. `PATH`.
3. På macOS og Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` og versjonene fra `nvm`. På Windows: `%APPDATA%\npm` og `Program Files\nodejs`.

OpenDevelop kjører serveren med den `node` det finner ved siden av den. Derfor virker `nvm`, og du trenger ikke å starte OpenDevelop fra en terminal.

## Hvis den ikke blir funnet {#if-it-is-not-found}

Når du da åpner en Dockerfile, legges det til en melding, ikke en feil, i **Feilliste**. Kilden er **Container Manager**, og den sier om det er Node.js eller npm-pakken som mangler. Fargingen virker fortsatt.

Velg **Åpne hjelpekobling** i hurtigmenyen til meldingen for å komme til denne siden. Installer det som mangler, som ovenfor, og åpne en Dockerfile på nytt.

## Hva som ble prøvd {#what-was-tried}

På macOS med Apple silicon, med `dockerfile-language-server-nodejs` 0.15.0 funnet i `PATH`, i IDE-en: problemer, fullføring, informasjon ved pekeren, Gå til definisjon, formatering, semantisk farging og panelet **Disposisjon** virket, også i en fil med navnet `Dockerfile.dev`. Lyspæren utførte en retting i redigeringsprogrammet. Et trinn fikk nytt navn i deklarasjonen og der det ble brukt. Navneendringen gikk gjennom språktjenesten; selve dialogboksen for nytt navn ble ikke prøvd. Meldingen om en manglende server, koblingen i den og det å finne serveren uten omstart ble prøvd med en erstatning for serveren.

På Linux besto bare testene av søket etter serveren, i en beholder. IDE-en ble ikke prøvd der. På Windows så utviklerne fargene, men ingen har prøvd språkserveren.
