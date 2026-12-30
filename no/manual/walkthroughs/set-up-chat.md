<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Sett opp Chat

Koble Codex, Claude Code eller OpenCode til Chat-vinduet.

Dette er gjennomgangen **Sett opp Chat** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort.

## 1. Installer et kommandolinjeverktøy {#install}

Chat virker med et verktøy du installerer selv. Ett er nok. Når du har Node.js på datamaskinen, åpner du panelet "Terminal" og kjører linjen du velger.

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

## 2. Logg på {#sign-in}

Kjør linjen for verktøyet ditt i panelet "Terminal" og svar på spørsmålene:

```bash
codex login
claude auth login
opencode auth login
```

Det du sender, går til tjenesten bak dette verktøyet, på dens vilkår.

## 3. Velg verktøyet i Chat {#open}

Åpne Chat-vinduet og velg verktøyet ditt i listen over agenter. Hvis det står "ikke installert", starter du OpenDevelop på nytt, slik at det nye verktøyet blir funnet.

Knapp i IDE-en: **Åpne Chat**

## 4. Spør om noe {#ask}

Åpne en løsning, skriv inn et spørsmål som "Hva gjør dette prosjektet?" og trykk på Ctrl+Enter. Hvis agenten vil endre filer eller kjøre en kommando, kan den be om tillatelse.

## 5. La den fullføre koden din {#complete}

Trykk på Alt+\\ i et redigeringsvindu for å be om et forslag, og på Tab for å godta det. Agenten og modellen for dette finner du i Verktøy > Alternativer > Tekstredigeringsprogram > AI-fullføring.

## Les mer {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
