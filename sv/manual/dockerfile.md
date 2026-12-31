# Syntaxfärgning och komplettering för Dockerfile

Detta ingår i tillägget Container Manager, ett av de [extra tilläggen](extra-addins.md), och det kräver OpenDevelop 6.0.0 eller senare.

OpenDevelop färgar Dockerfile-filer med enbart tillägget. Komplettering, information vid hovring, problem, formatering och dispositionen kräver en språkserver, som OpenDevelop inte installerar. Du behöver inte Docker.

## Vilka filer {#which-files}

Tillägget tar dessa namn, oavsett versaler och gemener:

- `Dockerfile` och `Dockerfile.*`
- `Containerfile` och `Containerfile.*`
- `*.dockerfile` och `*.containerfile`

En fil vars filnamnstillägg hör till ett annat språk stannar hos det språket. `Dockerfile.cs` är en C#-fil.

## Vad språkservern ger dig {#what-the-language-server-gives-you}

Med språkservern har en Dockerfile följande:

- Problem, i **Fellistan** och som vågiga understrykningar. De försvinner när texten har rättats.
- Komplettering, på begäran och medan du skriver.
- Information vid hovring.
- Gå till definition. På `COPY --from=build` går det till det steg som heter `build`.
- Formatering, som drar in fortsättningsrader.
- Semantisk färgning.
- Panelen **Disposition**.
- Byt namn. Sätt insättningspunkten på ett stegnamn och tryck på Ctrl+R, eller använd menyn **Sök**. Deklarationen och dess användningar, till exempel `COPY --from=...`, ändras tillsammans. Det nya namnet får innehålla `-` eller `.` endast om det gamla gör det.
- Snabbkorrigeringar. Glödlampan vid insättningspunkten erbjuder serverns korrigeringar, till exempel att ändra `from` till versaler.

Hitta referenser finns inte, eftersom den här servern inte erbjuder det.

## Installera språkservern {#install-the-language-server}

Du behöver två saker:

1. [Node.js](https://nodejs.org).
2. npm-paketet `dockerfile-language-server-nodejs`, vars kommando är `docker-langserver`. Det är den MIT-licensierade [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Installera Node.js och kör sedan:

```bash
npm install --global dockerfile-language-server-nodejs
```

Öppna därefter en Dockerfile igen. Du behöver inte starta om OpenDevelop.

## Var OpenDevelop letar {#where-opendevelop-looks}

OpenDevelop letar efter servern i den här ordningen och stannar vid den första plats som har den:

1. Miljövariabeln `OD_DOCKERFILE_LSP_BIN`, som innehåller serverns fullständiga sökväg. När den är satt söks ingenting annat.
2. `PATH`.
3. På macOS och Linux: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` och `nvm`-versionerna. På Windows: `%APPDATA%\npm` och `Program Files\nodejs`.

OpenDevelop kör servern med den `node` som det hittar bredvid den. Därför fungerar `nvm`, och du behöver inte starta OpenDevelop från en terminal.

## Om den inte hittas {#if-it-is-not-found}

Att öppna en Dockerfile lägger då till ett meddelande, inte ett fel, i **Fellistan**. Dess källa är **Container Manager**, och det anger om det är Node.js eller npm-paketet som saknas. Färgningen fungerar fortfarande.

Välj **Öppna hjälplänk** på meddelandets snabbmeny för att komma till den här sidan. Installera det som saknas, enligt ovan, och öppna en Dockerfile igen.

## Vad som har provats {#what-was-tried}

På macOS med Apple silicon, med `dockerfile-language-server-nodejs` 0.15.0 funnen på `PATH`, i utvecklingsmiljön: problem, komplettering, information vid hovring, Gå till definition, formatering, semantisk färgning och panelen **Disposition** fungerade, även i en fil med namnet `Dockerfile.dev`. Glödlampan tillämpade en korrigering i redigeraren. Ett steg bytte namn vid sin deklaration och sin användning. Det namnbytet gick genom språktjänsten; själva dialogrutan för namnbyte provades inte. Meddelandet om en saknad server, dess länk och att hitta servern utan omstart provades med en ersättare för servern.

På Linux klarade sig endast testerna av sökningen efter servern, i en behållare. Utvecklingsmiljön har inte provats där. På Windows såg utvecklarna färgerna, men ingen har provat språkservern.
