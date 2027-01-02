# Chat und KI-Codevervollständigung

Das Chatfenster ist Teil von OpenDevelop. Ein KI-Modell bringt es nicht mit. Es arbeitet mit den Befehlszeilentools Codex, Claude Code und OpenCode, die Sie selbst installieren und bei denen Sie sich selbst anmelden. Das Add-In [Copilot CLI for Chat](#github-copilot) fügt GitHub Copilot hinzu. Was Sie senden, und der Code drumherum, geht an den Dienst des verwendeten Tools, zu dessen Bedingungen.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Um den Schritten in der IDE zu folgen, verwenden Sie eine Einführung: [Chat einrichten](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Chat {#chat}

Öffnen Sie ihn mit **Ansicht > Chat**. Sie können das Modell wählen sowie dessen Denkaufwand und Schnellmodus, wo die Modelle diese haben. Während der Agent arbeitet, können Sie eine weitere Nachricht senden: Sie kann die Antwort lenken, in einer Warteschlange warten oder die Antwort abbrechen und sofort losgehen.

Die Agents können lesen, was die IDE weiß: das geöffnete Dokument mit nicht gespeicherten Änderungen, die **Fehlerliste**, die Projektmappe, die Aufrufliste und die Variablen eines angehaltenen Programms sowie die letzten Testergebnisse. Einen Build oder Testlauf können sie auf diesem Weg nicht starten. Was ein Agent liest, geht wie Ihre Nachrichten an den Dienst seines Tools.

Sie können den Agents auch Ihre eigenen MCP-Server geben, einmal für alle, unter **Extras > Optionen > Tools > MCP-Server**. Eine Datei `.mcp.json` im Ordner der geöffneten Projektmappe fügt ihre Server hinzu, wenn Sie [dem Ordner vertrauen](workspace-trust.md). Das habe ich nicht ausprobiert.

## GitHub Copilot {#github-copilot}

Das Add-In **Copilot CLI for Chat** aus [Zusätzliche Add-Ins](extra-addins.md) fügt GitHub Copilot CLI zu den Agenten des Chatfensters hinzu. Installieren Sie Copilot CLI 1.0 oder neuer mit `npm install -g @github/copilot` und melden Sie sich mit `copilot login` an. Findet OpenDevelop es nicht, setzen Sie die Variable `OD_COPILOT_BIN` auf den vollständigen Pfad. Die Entwickler haben das Add-In in OpenDevelop 6.0.2 unter Ubuntu installiert und Copilot CLI in der Agentenliste gefunden, als nicht installiert markiert. Eine Unterhaltung damit wurde nicht ausprobiert.

## KI-Codevervollständigung {#ai-code-completion}

Der im Chat gewählte Agent kann Code an der Einfügemarke vorschlagen. Drücken Sie **Alt+\\**, um einen Vorschlag anzufordern, und **Tab**, um ihn anzunehmen. Vorschläge beim Tippen sind standardmäßig ausgeschaltet. Um einen anderen Agent oder ein anderes Modell für die Vervollständigung zu verwenden, öffnen Sie **Extras > Optionen > Text-Editor > KI-Vervollständigung**.

## Was ausprobiert wurde {#what-was-tried}

Unter macOS mit Apple Silicon, mit einer Testversion von 6.0.0, über die Automatisierung der IDE: **Ansicht > Chat** ist vorhanden, und der Editor einer C#-Datei bietet die Vervollständigungsquelle des Chats an. Ich habe weder eine Nachricht gesendet noch einen Vorschlag angefordert, alles andere auf dieser Seite stammt daher aus den Versionshinweisen. Windows und Linux wurden nicht ausprobiert.
