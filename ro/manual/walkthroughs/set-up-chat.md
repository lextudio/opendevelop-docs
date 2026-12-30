<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Configurați Chat

Conectați Codex, Claude Code sau OpenCode la fereastra Chat.

Acesta este ghidul pas cu pas **Configurați Chat** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Instalați un instrument în linie de comandă {#install}

Chat funcționează cu un instrument pe care îl instalați chiar dumneavoastră. Unul este suficient. Având Node.js pe computer, deschideți panoul „Terminal” și rulați linia aleasă.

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

## 2. Conectați-vă {#sign-in}

Rulați linia instrumentului în panoul „Terminal” și răspundeți la întrebările lui:

```bash
codex login
claude auth login
opencode auth login
```

Ceea ce trimiteți ajunge la serviciul acestui instrument, în condițiile lui.

## 3. Alegeți instrumentul în Chat {#open}

Deschideți fereastra Chat și alegeți instrumentul din lista de agenți. Dacă apare „neinstalat”, reporniți OpenDevelop, ca să găsească noul instrument.

Buton în IDE: **Deschide Chat**

## 4. Întrebați ceva {#ask}

Deschideți o soluție, introduceți o întrebare precum „Ce face acest proiect?” și apăsați Ctrl+Enter. Dacă agentul vrea să modifice fișiere sau să ruleze o comandă, vă poate cere permisiunea.

## 5. Lăsați-l să vă completeze codul {#complete}

Într-un editor, apăsați Alt+\\ pentru a cere o sugestie și Tab pentru a o accepta. Agentul și modelul pentru aceasta se află în Instrumente > Opțiuni > Editor de text > Completare AI.

## Mai multe informații {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
