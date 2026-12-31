# Tradurre file .resx

Traduttore modifica le traduzioni di un'app. Apre un file di impostazioni cultura, come `Text.fr.resx`, che si trova accanto al file con i testi originali, `Text.resx`. Scegli la scheda **Traduttore** del file. Modifica anche i file gettext `.po`.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Traduci un programma](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Che cosa mostra {#what-it-shows}

Ogni riga è un testo, con l'originale, la tua traduzione e uno stato. Un testo senza traduzione è **Non tradotto**.

Traduttore controlla anche le traduzioni: segnaposto rotti come un `{0}` perso, le parole di un glossario e traduzioni che differiscono tra loro. Conserva uno stato di revisione, sostituisce il testo dopo un'anteprima, mostra accanto all'originale un'altra lingua come riferimento e può tradurre le voci mancanti con l'agente scelto in [Chat](chat.md). La traduzione invia i testi al servizio di quell'agente. Leggi le traduzioni automatiche prima di distribuirle.

## Che cosa è stato provato {#what-was-tried}

Su macOS con Apple silicon, con una versione di prova della 6.0.0, tramite l'automazione dell'IDE: un file francese con uno di due testi tradotti è stato conteggiato come tale, il `{0}` perso è stato segnalato e Traduttore ha pianificato la traduzione del testo mancante. Non ho eseguito la traduzione. Le funzioni di glossario, revisione, sostituzione e riferimento non sono state provate, e nemmeno Windows e Linux.
