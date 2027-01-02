# Chat a doplňování kódu pomocí AI

Okno Chat je součástí OpenDevelopu. Žádný model umělé inteligence nedodává. Pracuje s nástroji příkazového řádku Codex, Claude Code a OpenCode, které si sami nainstalujete a přihlásíte se do nich. Doplněk [Copilot CLI for Chat](#github-copilot) přidává GitHub Copilot. To, co pošlete, i okolní kód, jde do služby nástroje, který používáte, za jejích podmínek.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Nastavte Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Otevřete ho pomocí **Zobrazení > Chat**. Můžete zvolit model a u modelů, které je mají, i úroveň uvažování a rychlý režim. Zatímco agent pracuje, můžete poslat další zprávu: může usměrnit odpověď, čekat ve frontě nebo odpověď zastavit a odejít hned.

Agenti mohou číst to, co ví IDE: otevřený dokument včetně neuložených změn, **Seznam chyb**, řešení, zásobník volání a proměnné pozastaveného programu a poslední výsledky testů. Tímto způsobem nemohou spustit sestavení ani testovací běh. To, co agent přečte, jde do služby jeho nástroje, stejně jako vaše zprávy.

Agentům můžete také dát vlastní servery MCP, jednou pro všechny, v části **Nástroje > Možnosti > Nástroje > Servery MCP**. Soubor `.mcp.json` ve složce otevřeného řešení přidá své servery, když [složce důvěřujete](workspace-trust.md). To jsem nezkoušel.

## GitHub Copilot {#github-copilot}

Doplněk **Copilot CLI for Chat** z [dalších doplňků](extra-addins.md) přidává GitHub Copilot CLI k agentům okna Chat. Nainstalujte Copilot CLI 1.0 nebo novější příkazem `npm install -g @github/copilot` a přihlaste se příkazem `copilot login`. Pokud ho OpenDevelop nenajde, nastavte proměnnou `OD_COPILOT_BIN` na jeho úplnou cestu. Vývojáři nainstalovali doplněk do OpenDevelopu 6.0.2 v Ubuntu a našli Copilot CLI v seznamu agentů, označený jako nenainstalovaný. Konverzace s ním vyzkoušena nebyla.

## Doplňování kódu pomocí AI {#ai-code-completion}

Agent, kterého zvolíte v Chatu, může navrhovat kód v místě kurzoru. O návrh požádáte stisknutím **Alt+\\** a přijmete ho klávesou **Tab**. Návrhy během psaní jsou ve výchozím nastavení vypnuté. Chcete-li pro doplňování použít jiného agenta nebo model, otevřete **Nástroje > Možnosti > Textový editor > Doplňování pomocí AI**.

## Co bylo vyzkoušeno {#what-was-tried}

V macOS s čipem Apple s testovací verzí 6.0.0 prostřednictvím automatizace IDE: **Zobrazení > Chat** tam je a editor souboru C# nabízí zdroj doplňování z Chatu. Neposlal jsem zprávu ani nepožádal o návrh, takže vše ostatní na této stránce pochází z poznámek k vydání. Windows a Linux vyzkoušeny nebyly.
