# Chatt och AI-kodkomplettering

Chattfönstret ingår i OpenDevelop. Det kommer inte med någon AI-modell. Det fungerar med kommandoradsverktygen Codex, Claude Code och OpenCode, som du själv installerar och loggar in i. Tillägget [Copilot CLI for Chat](#github-copilot) lägger till GitHub Copilot. Det du skickar, och koden runt det, går till tjänsten för det verktyg som du använder, enligt dess villkor.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Konfigurera Chatt](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chatt {#chat}

Öppna den med **Visa > Chatt**. Du kan välja modell, och dess resonemangsnivå och snabbläge där modellen har sådana. Medan agenten arbetar kan du skicka ett till meddelande: det kan styra svaret, vänta i en kö, eller stoppa svaret och skickas direkt.

Agenterna kan läsa det som utvecklingsmiljön vet: det öppna dokumentet med ändringar som du inte har sparat, **Fellistan**, lösningen, anropsstacken och variablerna i ett pausat program samt de senaste testresultaten. De kan inte starta ett bygge eller en testkörning på det sättet. Det en agent läser går till verktygets tjänst, precis som dina meddelanden.

Du kan också ge agenterna dina egna MCP-servrar, en gång för alla, under **Verktyg > Inställningar > Verktyg > MCP-servrar**. En `.mcp.json`-fil i den öppna lösningens mapp lägger till sina servrar när du [litar på mappen](workspace-trust.md). Detta har jag inte provat.

## GitHub Copilot {#github-copilot}

Tillägget **Copilot CLI for Chat**, från [Extra tillägg](extra-addins.md), lägger till GitHub Copilot CLI bland agenterna i chattfönstret. Installera Copilot CLI 1.0 eller senare med `npm install -g @github/copilot` och logga in med `copilot login`. Om OpenDevelop inte hittar det anger du den fullständiga sökvägen i variabeln `OD_COPILOT_BIN`. Utvecklarna installerade tillägget i OpenDevelop 6.0.2 på Ubuntu och hittade Copilot CLI i listan över agenter, markerad som inte installerad. En konversation med det har inte provats.

## AI-kodkomplettering {#ai-code-completion}

Agenten som du väljer i Chatt kan föreslå kod vid insättningspunkten. Tryck på **Alt+\\** för att be om ett förslag och **Tab** för att godkänna det. Förslag medan du skriver är avstängda som standard. För att använda en annan agent eller modell för komplettering öppnar du **Verktyg > Inställningar > Textredigerare > AI-komplettering**.

## Vad som har provats {#what-was-tried}

På macOS med Apple silicon, med en testversion av 6.0.0, genom utvecklingsmiljöns automatisering: **Visa > Chatt** finns, och redigeraren för en C#-fil erbjuder kompletteringskällan från Chatt. Jag skickade inget meddelande och bad inte om något förslag, så allt annat på den här sidan kommer från versionsinformationen. Windows och Linux har inte provats.
