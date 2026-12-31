# Dockerfile-kleuring en -voltooiing

Dit is onderdeel van de invoegtoepassing Container Manager, een van de [extra invoegtoepassingen](extra-addins.md), en heeft OpenDevelop 6.0.0 of nieuwer nodig.

OpenDevelop kleurt Dockerfiles met alleen de invoegtoepassing. Voltooiing, knopinfo bij aanwijzen, problemen, opmaak en het overzicht hebben een taalserver nodig, die OpenDevelop niet installeert. U hebt geen Docker nodig.

## Welke bestanden {#which-files}

De invoegtoepassing neemt deze namen, in elke schrijfwijze met hoofd- of kleine letters:

- `Dockerfile` en `Dockerfile.*`
- `Containerfile` en `Containerfile.*`
- `*.dockerfile` en `*.containerfile`

Een bestand waarvan de extensie bij een andere taal hoort, blijft bij die taal. `Dockerfile.cs` is een C#-bestand.

## Wat de taalserver u biedt {#what-the-language-server-gives-you}

Met de taalserver heeft een Dockerfile het volgende:

- Problemen, in de **Foutenlijst** en als golvende onderstrepingen. Ze verdwijnen zodra de tekst is hersteld.
- Voltooiing, op verzoek en tijdens het typen.
- Knopinfo bij aanwijzen.
- Ga naar definitie. Op `COPY --from=build` gaat dit naar de fase met de naam `build`.
- Opmaak, die vervolgregels laat inspringen.
- Semantische kleuring.
- Het venster **Overzicht**.
- Naam wijzigen. Zet de cursor op een fasenaam en druk op Ctrl+R, of gebruik het menu **Zoeken**. De declaratie en het gebruik ervan, zoals `COPY --from=...`, veranderen samen. De nieuwe naam mag alleen `-` of `.` bevatten als de oude dat ook doet.
- Snelle oplossingen. De gloeilamp bij de cursor biedt de oplossingen van de server, bijvoorbeeld `from` in hoofdletters zetten.

Verwijzingen zoeken is niet beschikbaar, omdat deze server het niet biedt.

## De taalserver installeren {#install-the-language-server}

U hebt twee dingen nodig:

1. [Node.js](https://nodejs.org).
2. Het npm-pakket `dockerfile-language-server-nodejs`, waarvan de opdracht `docker-langserver` is. Het is de [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) onder de MIT-licentie.

Installeer Node.js en voer daarna uit:

```bash
npm install --global dockerfile-language-server-nodejs
```

Open daarna een willekeurig Dockerfile opnieuw. U hoeft OpenDevelop niet opnieuw te starten.

## Waar OpenDevelop zoekt {#where-opendevelop-looks}

OpenDevelop zoekt de server in deze volgorde en stopt bij de eerste plek waar hij is:

1. De omgevingsvariabele `OD_DOCKERFILE_LSP_BIN`, die het volledige pad van de server bevat. Als deze is ingesteld, wordt nergens anders gezocht.
2. Het `PATH`.
3. Op macOS en Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` en de `nvm`-versies. Op Windows: `%APPDATA%\npm` en `Program Files\nodejs`.

OpenDevelop voert de server uit met de `node` die het ernaast vindt. Zo werkt `nvm`, en u hoeft OpenDevelop niet vanuit een terminal te starten.

## Als hij niet wordt gevonden {#if-it-is-not-found}

Bij het openen van een Dockerfile wordt dan een bericht, geen fout, aan de **Foutenlijst** toegevoegd. De bron is **Container Manager**, en het vermeldt of Node.js of het npm-pakket ontbreekt. De kleuring werkt nog steeds.

Kies **Help-koppeling openen** in het contextmenu van het bericht om op deze pagina te komen. Installeer wat ontbreekt, zoals hierboven, en open opnieuw een Dockerfile.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS met Apple silicon, met `dockerfile-language-server-nodejs` 0.15.0 gevonden op het `PATH`, in de IDE: problemen, voltooiing, knopinfo, Ga naar definitie, opmaak, semantische kleuring en het venster **Overzicht** werkten, ook in een bestand met de naam `Dockerfile.dev`. De gloeilamp paste een oplossing in de editor toe. Een fase werd bij de declaratie en bij het gebruik hernoemd. Die hernoeming liep via de taalservice; het dialoogvenster Naam wijzigen zelf is niet uitgeprobeerd. Het bericht voor een ontbrekende server, de koppeling ervan en het vinden van de server zonder herstart zijn uitgeprobeerd met een vervanging voor de server.

Op Linux zijn alleen de tests van het zoeken naar de server geslaagd, in een container. De IDE is daar niet uitgeprobeerd. Op Windows hebben de ontwikkelaars de kleuren gezien, maar niemand heeft de taalserver uitgeprobeerd.
