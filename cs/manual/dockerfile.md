# Zvýrazňování a doplňování v souborech Dockerfile

Je to součást doplňku Container Manager, jednoho z [dalších doplňků](extra-addins.md), a vyžaduje OpenDevelop 6.0.0 nebo novější.

OpenDevelop obarvuje soubory Dockerfile pomocí samotného doplňku. Doplňování, informace po najetí myší, hlášení problémů, formátování a osnova vyžadují jazykový server, který OpenDevelop neinstaluje. Docker nepotřebujete.

## Které soubory {#which-files}

Doplněk přijímá tyto názvy s libovolnou velikostí písmen:

- `Dockerfile` a `Dockerfile.*`
- `Containerfile` a `Containerfile.*`
- `*.dockerfile` a `*.containerfile`

Soubor, jehož přípona patří jinému jazyku, zůstává u tohoto jazyka. `Dockerfile.cs` je soubor C#.

## Co vám dá jazykový server {#what-the-language-server-gives-you}

S jazykovým serverem má Dockerfile toto:

- Problémy v **Seznamu chyb** a jako vlnovky. Po opravě textu zmizí.
- Doplňování na požádání i během psaní.
- Informace po najetí myší.
- Přejít k definici. U `COPY --from=build` přejde na fázi s názvem `build`.
- Formátování, které odsazuje pokračovací řádky.
- Sémantické obarvování.
- Panel **Osnova**.
- Přejmenování. Umístěte kurzor na název fáze a stiskněte Ctrl+R, nebo použijte nabídku **Hledat**. Deklarace a její použití, například `COPY --from=...`, se změní společně. Nový název může obsahovat `-` nebo `.` jen tehdy, když je obsahuje starý.
- Rychlé opravy. Žárovka u kurzoru nabízí opravy od serveru, například změnu `from` na velká písmena.

Najít odkazy není k dispozici, protože tento server to nenabízí.

## Instalace jazykového serveru {#install-the-language-server}

Potřebujete dvě věci:

1. [Node.js](https://nodejs.org).
2. Balíček npm `dockerfile-language-server-nodejs`, jehož příkaz je `docker-langserver`. Jde o [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) pod licencí MIT.

Nainstalujte Node.js a potom spusťte:

```bash
npm install --global dockerfile-language-server-nodejs
```

Potom znovu otevřete libovolný Dockerfile. OpenDevelop nemusíte restartovat.

## Kde OpenDevelop hledá {#where-opendevelop-looks}

OpenDevelop hledá server v tomto pořadí a zastaví se na prvním místě, kde ho najde:

1. Proměnná prostředí `OD_DOCKERFILE_LSP_BIN`, která obsahuje úplnou cestu k serveru. Když je nastavena, nic jiného se neprohledává.
2. `PATH`.
3. V macOS a Linuxu: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` a verze `nvm`. Ve Windows: `%APPDATA%\npm` a `Program Files\nodejs`.

OpenDevelop spouští server s `node`, který najde vedle něj. `nvm` tedy funguje a OpenDevelop nemusíte spouštět z terminálu.

## Když se nenajde {#if-it-is-not-found}

Otevření souboru Dockerfile pak přidá do **Seznamu chyb** zprávu, ne chybu. Jejím zdrojem je **Container Manager** a uvádí, zda chybí Node.js, nebo balíček npm. Obarvování stále funguje.

V kontextové nabídce zprávy zvolte **Otevřít odkaz nápovědy** a dostanete se na tuto stránku. Nainstalujte, co chybí, jak je popsáno výše, a znovu otevřete Dockerfile.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS s čipem Apple s `dockerfile-language-server-nodejs` 0.15.0 nalezeným v `PATH`, v IDE: hlášení problémů, doplňování, informace po najetí myší, Přejít k definici, formátování, sémantické obarvování a panel **Osnova** fungovaly, i v souboru s názvem `Dockerfile.dev`. Žárovka v editoru použila opravu. Fáze byla přejmenována v deklaraci i v místě použití. Toto přejmenování prošlo jazykovou službou; samotné dialogové okno přejmenování vyzkoušeno nebylo. Zpráva o chybějícím serveru, její odkaz a nalezení serveru bez restartu byly vyzkoušeny s náhradou za server.

V Linuxu prošly jen testy vyhledávání serveru v kontejneru. IDE tam vyzkoušeno nebylo. Ve Windows vývojáři viděli barvy, ale jazykový server nikdo nezkoušel.
