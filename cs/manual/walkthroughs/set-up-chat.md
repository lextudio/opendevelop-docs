<!-- Vygenerováno z OpenDevelopu skriptem scripts/generate-walkthroughs.mjs. Neupravujte: změňte text v IDE. -->

# Nastavte Chat

Propojte Codex, Claude Code nebo OpenCode s oknem Chat.

Toto je průvodce **Nastavte Chat** z IDE. Tam **Nápověda > Průvodci** zobrazí stejné kroky a označí, co jste už udělali.

## 1. Nainstalujte nástroj příkazového řádku {#install}

Chat pracuje s nástrojem, který si nainstalujete sami. Stačí jeden. Máte-li v počítači Node.js, otevřete panel „Terminál“ a spusťte řádek podle svého výběru.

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

## 2. Přihlaste se {#sign-in}

V panelu „Terminál“ spusťte řádek svého nástroje a odpovězte na jeho otázky:

```bash
codex login
claude auth login
opencode auth login
```

To, co odešlete, jde do služby tohoto nástroje za jejích podmínek.

## 3. Vyberte nástroj v Chatu {#open}

Otevřete okno Chat a v seznamu agentů vyberte svůj nástroj. Pokud je u něj „nenainstalováno“, restartujte OpenDevelop, aby nový nástroj našel.

Tlačítko v IDE: **Otevřít Chat**

## 4. Zeptejte se {#ask}

Otevřete řešení, zadejte otázku, například „Co dělá tento projekt?“, a stiskněte Ctrl+Enter. Pokud chce agent měnit soubory nebo spustit příkaz, může vás požádat o svolení.

## 5. Nechte si doplňovat kód {#complete}

V editoru stiskněte Alt+\\ pro vyžádání návrhu a Tab pro jeho přijetí. Agenta a model k tomu najdete v Nástroje > Možnosti > Textový editor > Doplňování pomocí AI.

## Další informace {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
