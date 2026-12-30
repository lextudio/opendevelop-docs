<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Chat instellen

Verbind Codex, Claude Code of OpenCode met het venster Chat.

Dit is de rondleiding **Chat instellen** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Installeer een opdrachtregelprogramma {#install}

Chat werkt met een programma dat u zelf installeert. Eén is genoeg. Als Node.js op uw computer staat, opent u het venster "Terminal" en voert u de regel van uw keuze uit.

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

## 2. Aanmelden {#sign-in}

Voer de regel van uw programma uit in het venster "Terminal" en beantwoord de vragen:

```bash
codex login
claude auth login
opencode auth login
```

Wat u verzendt, gaat naar de service van dit programma, onder diens voorwaarden.

## 3. Kies het programma in Chat {#open}

Open het venster Chat en kies uw programma in de lijst met agents. Staat er "niet geïnstalleerd", start OpenDevelop dan opnieuw, zodat het nieuwe programma wordt gevonden.

Knop in de IDE: **Chat openen**

## 4. Stel een vraag {#ask}

Open een oplossing, typ een vraag zoals "Wat doet dit project?" en druk op Ctrl+Enter. Als de agent bestanden wil wijzigen of een opdracht wil uitvoeren, kan hij om uw toestemming vragen.

## 5. Laat uw code aanvullen {#complete}

Druk in een editor op Alt+\\ om een suggestie te vragen en op Tab om die over te nemen. De agent en het model hiervoor stelt u in bij Extra > Opties > Tekstbewerker > AI-aanvulling.

## Meer lezen {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
