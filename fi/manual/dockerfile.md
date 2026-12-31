# Dockerfile-tiedostojen korostus ja täydennys

Tämä on osa Säiliöiden hallinta -apuohjelmaa, joka on yksi [ylimääräisistä apuohjelmista](extra-addins.md), ja se vaatii OpenDevelop 6.0.0:n tai uudemman.

OpenDevelop värittää Dockerfile-tiedostot pelkällä apuohjelmalla. Täydennys, osoitusvihjeet, ongelmat, muotoilu ja jäsennys vaativat kielipalvelimen, jota OpenDevelop ei asenna. Dockeria et tarvitse.

## Mitkä tiedostot {#which-files}

Apuohjelma hyväksyy nämä nimet millä tahansa kirjainkoolla:

- `Dockerfile` ja `Dockerfile.*`
- `Containerfile` ja `Containerfile.*`
- `*.dockerfile` ja `*.containerfile`

Tiedosto, jonka tunniste kuuluu toiselle kielelle, pysyy sen kielen tiedostona. `Dockerfile.cs` on C#-tiedosto.

## Mitä kielipalvelin antaa {#what-the-language-server-gives-you}

Kielipalvelimen kanssa Dockerfile-tiedostolla on nämä:

- Ongelmat **Virheluettelossa** ja aaltoviivoina. Ne katoavat, kun teksti on korjattu.
- Täydennys pyydettäessä ja kirjoittaessa.
- Osoitusvihje.
- Siirry määritelmään. Kohdassa `COPY --from=build` se siirtyy vaiheeseen, jonka nimi on `build`.
- Muotoilu, joka sisentää jatkorivit.
- Semanttinen väritys.
- **Jäsennys**-paneeli.
- Uudelleennimeäminen. Vie kohdistin vaiheen nimen kohdalle ja paina Ctrl+R tai käytä **Haku**-valikkoa. Määrittely ja sen käyttökohteet, kuten `COPY --from=...`, muuttuvat yhdessä. Uusi nimi saa sisältää merkkejä `-` tai `.` vain, jos vanhakin sisältää.
- Pikakorjaukset. Kohdistimen kohdalla oleva hehkulamppu tarjoaa palvelimen korjaukset, esimerkiksi `from`-sanan muuttamisen isoille kirjaimille.

Etsi viittaukset ei ole käytettävissä, koska tämä palvelin ei tarjoa sitä.

## Asenna kielipalvelin {#install-the-language-server}

Tarvitset kaksi asiaa:

1. [Node.js](https://nodejs.org).
2. npm-paketin `dockerfile-language-server-nodejs`, jonka komento on `docker-langserver`. Se on MIT-lisensoitu [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server).

Asenna Node.js ja suorita sitten:

```bash
npm install --global dockerfile-language-server-nodejs
```

Avaa sen jälkeen mikä tahansa Dockerfile uudelleen. OpenDevelopia ei tarvitse käynnistää uudelleen.

## Mistä OpenDevelop etsii {#where-opendevelop-looks}

OpenDevelop etsii palvelinta tässä järjestyksessä ja lopettaa ensimmäiseen paikkaan, jossa se on:

1. Ympäristömuuttuja `OD_DOCKERFILE_LSP_BIN`, joka sisältää palvelimen täydellisen polun. Kun se on asetettu, muualta ei etsitä.
2. `PATH`.
3. macOS:ssä ja Linuxissa: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` ja `nvm`-versiot. Windowsissa: `%APPDATA%\npm` ja `Program Files\nodejs`.

OpenDevelop suorittaa palvelimen sen vierestä löytämällään `node`-ohjelmalla. Siksi `nvm` toimii, eikä OpenDevelopia tarvitse käynnistää terminaalista.

## Jos palvelinta ei löydy {#if-it-is-not-found}

Dockerfile-tiedoston avaaminen lisää silloin **Virheluetteloon** viestin, ei virhettä. Sen lähde on **Säiliöiden hallinta**, ja se kertoo, puuttuuko Node.js vai npm-paketti. Väritys toimii silti.

Valitse viestin pikavalikosta **Avaa ohjelinkki** päästäksesi tälle sivulle. Asenna puuttuva kuten edellä ja avaa Dockerfile uudelleen.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä Apple-sirulla, kun `dockerfile-language-server-nodejs` 0.15.0 löytyi `PATH`-muuttujasta, IDE:ssä: ongelmat, täydennys, osoitusvihje, Siirry määritelmään, muotoilu, semanttinen väritys ja **Jäsennys**-paneeli toimivat, myös tiedostossa nimeltä `Dockerfile.dev`. Hehkulamppu teki korjauksen editorissa. Vaihe nimettiin uudelleen sekä määrittelyssä että käyttökohteessa. Uudelleennimeäminen kulki kielipalvelun kautta; itse uudelleennimeämisikkunaa ei kokeiltu. Puuttuvan palvelimen viestiä, sen linkkiä ja palvelimen löytämistä ilman uudelleenkäynnistystä kokeiltiin palvelimen korvikkeella.

Linuxissa läpäisivät vain palvelimen haun testit säiliössä. IDE:tä ei kokeiltu siellä. Windowsissa kehittäjät näkivät värit, mutta kukaan ei ole kokeillut kielipalvelinta.
