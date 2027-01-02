# Chat og KI-kodefullføring

Chat-vinduet er en del av OpenDevelop. Det følger ikke med noen KI-modell. Det virker med kommandolinjeverktøyene Codex, Claude Code og OpenCode, som du installerer og logger på selv. Tillegget [Copilot CLI for Chat](#github-copilot) legger til GitHub Copilot. Det du sender, og koden rundt, går til tjenesten til det verktøyet du bruker, under vilkårene der.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Bruk en gjennomgang for å følge trinnene i IDE-en: [Sett opp Chat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Åpne det med **Vis > Chat**. Du kan velge modellen, og resonneringsnivået og hurtigmodusen der modellen har dem. Mens agenten arbeider, kan du sende en ny melding: Den kan styre svaret, vente i en kø eller stoppe svaret og sendes med en gang.

Agentene kan lese det IDE-en vet: det åpne dokumentet med endringer du ikke har lagret, **Feilliste**, løsningen, kallstakken og variablene i et program på pause og de siste testresultatene. De kan ikke starte en bygging eller en testkjøring på denne måten. Det en agent leser, går til tjenesten til verktøyet, på samme måte som meldingene dine.

Du kan også gi agentene dine egne MCP-servere, én gang for alle, i **Verktøy > Alternativer > Verktøy > MCP-servere**. En `.mcp.json`-fil i mappen til den åpne løsningen legger til serverne sine når du [klarerer mappen](workspace-trust.md). Jeg har ikke prøvd dette.

## GitHub Copilot {#github-copilot}

Tillegget **Copilot CLI for Chat**, fra [Ekstra tillegg](extra-addins.md), legger GitHub Copilot CLI til agentene i Chat-vinduet. Installer Copilot CLI 1.0 eller nyere med `npm install -g @github/copilot` og logg på med `copilot login`. Hvis OpenDevelop ikke finner det, setter du variabelen `OD_COPILOT_BIN` til den fullstendige banen. Utviklerne installerte tillegget i OpenDevelop 6.0.2 på Ubuntu og fant Copilot CLI i listen over agenter, merket som ikke installert. En samtale med det ble ikke prøvd.

## KI-kodefullføring {#ai-code-completion}

Agenten du velger i Chat, kan foreslå kode ved markøren. Trykk på **Alt+\\** for å be om et forslag, og på **Tab** for å godta det. Forslag mens du skriver er slått av som standard. For å bruke en annen agent eller modell til fullføring åpner du **Verktøy > Alternativer > Tekstredigeringsprogram > AI-fullføring**.

## Hva som ble prøvd {#what-was-tried}

På macOS med Apple silicon, med en testversjon av 6.0.0, gjennom automatiseringen i IDE-en: **Vis > Chat** finnes, og redigeringsprogrammet for en C#-fil tilbyr fullføringskilden fra Chat. Jeg sendte ingen melding og ba ikke om noe forslag, så alt annet på denne siden kommer fra utgivelsesmerknadene. Windows og Linux ble ikke prøvd.
