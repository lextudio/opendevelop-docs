# Czat i uzupełnianie kodu przez AI

Okno Czat jest częścią OpenDevelop. Nie zawiera modelu AI. Współpracuje z narzędziami wiersza polecenia Codex, Claude Code i OpenCode, które instalujesz i w których logujesz się samodzielnie. Dodatek [Copilot CLI for Chat](#github-copilot) dodaje GitHub Copilot. To, co wysyłasz, i otaczający kod trafiają do usługi używanego narzędzia, na jej warunkach.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Skonfiguruj Czat](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Czat {#chat}

Otwórz go poleceniem **Widok > Czat**. Możesz wybrać model oraz jego poziom rozumowania i tryb szybki, jeśli model je ma. Gdy agent pracuje, możesz wysłać kolejną wiadomość: może ona pokierować odpowiedzią, poczekać w kolejce albo zatrzymać odpowiedź i zostać wysłana od razu.

Agenci mogą odczytać to, co wie środowisko IDE: otwarty dokument z niezapisanymi zmianami, **Listę błędów**, rozwiązanie, stos wywołań i zmienne wstrzymanego programu oraz wyniki ostatnich testów. Nie mogą w ten sposób uruchomić budowania ani testów. To, co agent odczyta, trafia do usługi jego narzędzia, tak jak Twoje wiadomości.

Możesz też udostępnić agentom własne serwery MCP, raz dla wszystkich, w **Narzędzia > Opcje > Narzędzia > Serwery MCP**. Plik `.mcp.json` w folderze otwartego rozwiązania dodaje jego serwery, gdy [zaufasz folderowi](workspace-trust.md). Tego nie wypróbowałem.

## GitHub Copilot {#github-copilot}

Dodatek **Copilot CLI for Chat** z [dodatkowych dodatków](extra-addins.md) dodaje GitHub Copilot CLI do agentów okna Czat. Zainstaluj Copilot CLI 1.0 lub nowszy poleceniem `npm install -g @github/copilot` i zaloguj się poleceniem `copilot login`. Jeśli OpenDevelop go nie znajduje, ustaw zmienną `OD_COPILOT_BIN` na jego pełną ścieżkę. Programiści zainstalowali dodatek w OpenDevelop 6.0.2 w systemie Ubuntu i znaleźli Copilot CLI na liście agentów, oznaczony jako niezainstalowany. Rozmowy z nim nie wypróbowano.

## Uzupełnianie kodu przez AI {#ai-code-completion}

Agent wybrany w Czacie może proponować kod w miejscu kursora. Naciśnij **Alt+\\**, aby poprosić o sugestię, i **Tab**, aby ją przyjąć. Sugestie podczas pisania są domyślnie wyłączone. Aby do uzupełniania użyć innego agenta lub modelu, otwórz **Narzędzia > Opcje > Edytor tekstu > Uzupełnianie AI**.

## Co wypróbowano {#what-was-tried}

W systemie macOS z procesorem Apple silicon, z testową wersją 6.0.0, przez automatyzację środowiska IDE: polecenie **Widok > Czat** istnieje, a edytor pliku C# oferuje źródło uzupełniania z Czatu. Nie wysłałem wiadomości ani nie poprosiłem o sugestię, więc wszystko inne na tej stronie pochodzi z informacji o wydaniu. Systemów Windows i Linux nie wypróbowano.
