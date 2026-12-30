<!-- Luotu OpenDevelopista skriptillä scripts/generate-walkthroughs.mjs. Älä muokkaa: muuta teksti IDE:ssä. -->

# Ota Keskustelu käyttöön

Yhdistä Codex, Claude Code tai OpenCode Keskustelu-ikkunaan.

Tämä on IDE:n opastus **Ota Keskustelu käyttöön**. IDE:ssä **Ohje > Opastukset** näyttää samat vaiheet ja merkitsee tehdyt.

## 1. Asenna komentorivityökalu {#install}

Keskustelu toimii työkalulla, jonka asennat itse. Yksi riittää. Kun tietokoneessasi on Node.js, avaa Terminaali-paneeli ja suorita haluamasi rivi.

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. Kirjaudu sisään {#sign-in}

Suorita työkalusi rivi Terminaali-paneelissa ja vastaa sen kysymyksiin:

```bash
codex login
claude auth login
opencode auth login
```

Lähettämäsi tiedot menevät tämän työkalun palveluun sen ehtojen mukaisesti.

## 3. Valitse työkalu Keskustelussa {#open}

Avaa Keskustelu-ikkuna ja valitse työkalusi agenttien luettelosta. Jos siinä lukee "ei asennettu", käynnistä OpenDevelop uudelleen, jotta se löytää uuden työkalun.

Painike IDE:ssä: **Avaa Keskustelu**

## 4. Kysy jotakin {#ask}

Avaa ratkaisu, kirjoita kysymys, kuten "Mitä tämä projekti tekee?", ja paina Ctrl+Enter. Jos agentti haluaa muuttaa tiedostoja tai suorittaa komennon, se voi pyytää lupaasi.

## 5. Anna sen täydentää koodiasi {#complete}

Paina editorissa Alt+\\ pyytääksesi ehdotusta ja Tab hyväksyäksesi sen. Tähän käytettävä agentti ja malli ovat kohdassa Työkalut > Asetukset > Tekstieditori > Tekoälytäydennys.

## Lue lisää {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
