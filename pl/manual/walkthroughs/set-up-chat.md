<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Skonfiguruj Czat

Połącz Codex, Claude Code lub OpenCode z oknem Czat.

To jest przewodnik **Skonfiguruj Czat** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano.

## 1. Zainstaluj narzędzie wiersza poleceń {#install}

Czat działa z narzędziem, które instalujesz samodzielnie. Wystarczy jedno. Mając Node.js na komputerze, otwórz panel „Terminal” i wykonaj wybrany wiersz.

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

## 2. Zaloguj się {#sign-in}

Wykonaj wiersz swojego narzędzia w panelu „Terminal” i odpowiedz na jego pytania:

```bash
codex login
claude auth login
opencode auth login
```

To, co wysyłasz, trafia do usługi tego narzędzia na jej warunkach.

## 3. Wybierz narzędzie w Czacie {#open}

Otwórz okno Czat i wybierz swoje narzędzie z listy agentów. Jeśli widnieje „nie zainstalowano”, uruchom ponownie OpenDevelop, aby znalazł nowe narzędzie.

Przycisk w środowisku IDE: **Otwórz Czat**

## 4. Zadaj pytanie {#ask}

Otwórz rozwiązanie, wpisz pytanie, na przykład „Co robi ten projekt?”, i naciśnij Ctrl+Enter. Jeśli agent chce zmienić pliki lub wykonać polecenie, może poprosić o zgodę.

## 5. Pozwól uzupełniać Twój kod {#complete}

W edytorze naciśnij Alt+\\, aby poprosić o sugestię, i Tab, aby ją przyjąć. Agenta i model do tego ustawisz w Narzędzia > Opcje > Edytor Tekstu > Uzupełnianie AI.

## Więcej informacji {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
