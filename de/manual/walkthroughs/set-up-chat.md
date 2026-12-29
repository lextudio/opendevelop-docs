<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Chat einrichten

Verbinden Sie Codex, Claude Code oder OpenCode mit dem Chat-Fenster.

Dies ist die Einführung **Chat einrichten** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein Befehlszeilenwerkzeug installieren {#install}

Der Chat arbeitet mit einem Werkzeug, das Sie selbst installieren. Eines genügt. Wenn Node.js auf Ihrem Computer vorhanden ist, öffnen Sie den Bereich „Terminal“ und führen Sie die Zeile Ihrer Wahl aus.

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

## 2. Anmelden {#sign-in}

Führen Sie im Bereich „Terminal“ die Zeile Ihres Werkzeugs aus und beantworten Sie seine Fragen:

```bash
codex login
claude auth login
opencode auth login
```

Was Sie senden, geht an den Dienst dieses Werkzeugs und unterliegt dessen Bedingungen.

## 3. Werkzeug im Chat auswählen {#open}

Öffnen Sie das Chat-Fenster und wählen Sie Ihr Werkzeug in der Liste der Agenten. Steht dort „nicht installiert“, starten Sie OpenDevelop neu, damit es das neue Werkzeug findet.

Schaltfläche in der IDE: **Chat öffnen**

## 4. Etwas fragen {#ask}

Öffnen Sie eine Projektmappe, geben Sie eine Frage ein, etwa „Was macht dieses Projekt?“, und drücken Sie Strg+Eingabetaste. Wenn der Agent Dateien ändern oder einen Befehl ausführen will, fragt er eventuell nach Ihrer Erlaubnis.

## 5. Code vervollständigen lassen {#complete}

Drücken Sie in einem Editor Alt+\\, um einen Vorschlag anzufordern, und Tab, um ihn anzunehmen. Agent und Modell dafür finden Sie unter Extras > Optionen > Text Editor > KI-Vervollständigung.

## Mehr dazu {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
