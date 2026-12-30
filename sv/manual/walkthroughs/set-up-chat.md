<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Konfigurera Chatt

Koppla Codex, Claude Code eller OpenCode till fönstret "Chatt".

Det här är genomgången **Konfigurera Chatt** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort.

## 1. Installera ett kommandoradsverktyg {#install}

Chatt arbetar med ett verktyg som du installerar själv. Det räcker med ett. Med Node.js på datorn öppnar du panelen "Terminal" och kör den rad du väljer.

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

## 2. Logga in {#sign-in}

Kör raden för ditt verktyg i panelen "Terminal" och följ frågorna:

```bash
codex login
claude auth login
opencode auth login
```

Det du skickar går till verktygets tjänst, enligt dess villkor.

## 3. Välj verktyget i Chatt {#open}

Öppna fönstret "Chatt" och välj ditt verktyg i listan över agenter. Om det står "inte installerad" startar du om OpenDevelop så att det hittar det nya verktyget.

Knapp i IDE:n: **Öppna Chatt**

## 4. Fråga något {#ask}

Öppna en lösning, skriv en fråga som "Vad gör det här projektet?" och tryck på Ctrl+Retur. Om agenten vill ändra filer eller köra ett kommando kan den be om din tillåtelse.

## 5. Låt den komplettera din kod {#complete}

Tryck på Alt+\\ i en redigerare för att be om ett förslag och på Tabb för att godta det. Agenten och modellen för detta finns i "Verktyg > Inställningar > Textredigerare > AI-komplettering".

## Läs mer {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
