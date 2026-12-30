<!-- Generato da OpenDevelop con scripts/generate-walkthroughs.mjs. Non modificare: cambia il testo nell’IDE. -->

# Configura la Chat

Collega Codex, Claude Code o OpenCode alla finestra Chat.

Questa è la guida passo passo **Configura la Chat** dell’IDE. Lì **Aiuto > Guide passo passo** mostra gli stessi passaggi e segna quelli che hai già completato.

## 1. Installa uno strumento da riga di comando {#install}

La Chat funziona con uno strumento che installi tu. Ne basta uno. Con Node.js sul computer, apri il riquadro "Terminale" ed esegui la riga che preferisci.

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

## 2. Accedi {#sign-in}

Esegui la riga del tuo strumento nel riquadro "Terminale" e rispondi alle sue domande:

```bash
codex login
claude auth login
opencode auth login
```

Ciò che invii va al servizio di questo strumento, alle sue condizioni.

## 3. Scegli lo strumento nella Chat {#open}

Apri la finestra Chat e scegli il tuo strumento nell'elenco degli agenti. Se appare "non installato", riavvia OpenDevelop, così trova il nuovo strumento.

Pulsante nell’IDE: **Apri Chat**

## 4. Chiedi qualcosa {#ask}

Apri una soluzione, scrivi una domanda come "Che cosa fa questo progetto?" e premi Ctrl+Invio. Se l'agente vuole modificare file o eseguire un comando, può chiederti il permesso.

## 5. Fagli completare il tuo codice {#complete}

In un editor, premi Alt+\\ per chiedere un suggerimento e Tab per accettarlo. L'agente e il modello per questa funzione sono in Strumenti > Opzioni > Editor del Testo > Completamento IA.

## Altre informazioni {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
