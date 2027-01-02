# Chat en AI-codevoltooiing

Het venster Chat is onderdeel van OpenDevelop. Er wordt geen AI-model meegeleverd. Het werkt met de opdrachtregelprogramma’s Codex, Claude Code en OpenCode, die u zelf installeert en waarbij u zich zelf aanmeldt. De invoegtoepassing [Copilot CLI for Chat](#github-copilot) voegt GitHub Copilot toe. Wat u verzendt, en de code eromheen, gaat naar de service van het programma dat u gebruikt, onder de voorwaarden ervan.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Gebruik een rondleiding om de stappen in de IDE te volgen: [Chat instellen](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Open het met **Weergave > Chat**. U kunt het model kiezen, en de redeneerinspanning en snelle modus waar het model die heeft. Terwijl de agent werkt, kunt u nog een bericht sturen: het kan het antwoord bijsturen, in een wachtrij wachten, of het antwoord stoppen en meteen worden verzonden.

De agents kunnen lezen wat de IDE weet: het geopende document met wijzigingen die u niet hebt opgeslagen, de **Foutenlijst**, de oplossing, de aanroepstack en variabelen van een gepauzeerd programma en de laatste testresultaten. Ze kunnen op deze manier geen build of testuitvoering starten. Wat een agent leest, gaat naar de service van zijn programma, net als uw berichten.

U kunt de agents ook uw eigen MCP-servers geven, één keer voor allemaal, in **Extra > Opties > Hulpprogramma's > MCP-servers**. Een `.mcp.json`-bestand in de map van de geopende oplossing voegt de servers ervan toe wanneer u [de map vertrouwt](workspace-trust.md). Dit heb ik niet uitgeprobeerd.

## GitHub Copilot {#github-copilot}

De invoegtoepassing **Copilot CLI for Chat**, uit [Extra invoegtoepassingen](extra-addins.md), voegt GitHub Copilot CLI toe aan de agents van het venster Chat. Installeer Copilot CLI 1.0 of later met `npm install -g @github/copilot` en meld u aan met `copilot login`. Als OpenDevelop het niet vindt, stelt u de variabele `OD_COPILOT_BIN` in op het volledige pad ervan. De ontwikkelaars hebben de invoegtoepassing onder Ubuntu in OpenDevelop 6.0.2 geïnstalleerd en vonden Copilot CLI in de lijst met agents, gemarkeerd als niet geïnstalleerd. Een gesprek ermee is niet geprobeerd.

## AI-codevoltooiing {#ai-code-completion}

De agent die u in Chat kiest, kan code voorstellen bij de cursor. Druk op **Alt+\\** om een suggestie te vragen en op **Tab** om deze te accepteren. Suggesties tijdens het typen staan standaard uit. Open **Extra > Opties > Teksteditor > AI-aanvulling** om een andere agent of een ander model voor voltooiing te gebruiken.

## Wat is uitgeprobeerd {#what-was-tried}

Op macOS met Apple silicon, met een testversie van 6.0.0, via de automatisering van de IDE: **Weergave > Chat** is aanwezig en de editor van een C#-bestand biedt de voltooiingsbron van Chat. Ik heb geen bericht verzonden en niet om een suggestie gevraagd, dus al het andere op deze pagina komt uit de releaseopmerkingen. Windows en Linux zijn niet uitgeprobeerd.
