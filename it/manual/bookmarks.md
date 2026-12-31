# Segnalibri

Un segnalibro contrassegna una riga a cui vuoi tornare. Il riquadro **Segnalibri** li elenca tutti, e i suoi pulsanti saltano dall'uno al successivo.

Questi passaggi sono stati provati su macOS in OpenDevelop 5.9.8 con l'esempio TipCalculator di [Il tuo primo programma OpenAvalon](../ui-framework/first-program.md). Dove il testo dice 6.0, li ho provati di nuovo in una versione di prova della 6.0.0.

## Impostare un segnalibro {#set-a-bookmark}

Posiziona il cursore su una riga e premi Ctrl+M, oppure scegli **Cerca > Attiva/disattiva segnalibro**. Nel margine a sinistra del numero di riga compare l'icona di un segnalibro. Premi di nuovo Ctrl+M sulla stessa riga per rimuoverlo.

![Due segnalibri in Tip.cs e il riquadro Segnalibri](../../manual/images/bookmarks.png)

Nella prova, i segnalibri sono stati impostati sulle righe 10 e 21 di `Tip.cs` con Ctrl+M. L'icona è comparsa sulla riga 10 e il riquadro **Segnalibri** elencava `Tip.cs @line 10` e `Tip.cs @line 21`.

## Il riquadro Segnalibri {#the-bookmarks-pad}

Il riquadro si apre dalla voce **Strumenti** del menu Finestra. La sua barra degli strumenti ha cinque pulsanti, da sinistra a destra:

| Pulsante | Che cosa fa |
|---|---|
| Imposta/rimuove il segnalibro nella riga corrente | Come Ctrl+M. |
| Vai al segnalibro precedente | Sposta il cursore al segnalibro precedente. |
| Vai al segnalibro successivo | Sposta il cursore al segnalibro successivo. |
| Elimina segnalibro | Rimuove il segnalibro selezionato. |
| Elimina tutti i segnalibri in tutti i documenti aperti | Rimuove tutti i segnalibri, in tutti i file aperti. |

Con il cursore sulla riga 1, **Vai al segnalibro successivo** lo ha spostato alla riga 10 e poi alla riga 21, e **Vai al segnalibro precedente** lo ha riportato alla riga 10. La barra di stato mostrava la riga. **Elimina segnalibro** ha rimosso il segnalibro selezionato e conservato l'altro. **Elimina tutti i segnalibri in tutti i documenti aperti** ha svuotato l'elenco. Ctrl+M su una riga che ha già un segnalibro lo ha rimosso.

Quando nella 6.0 ho aggiunto tre righe in cima al file, l'icona nel margine è scesa insieme alla sua riga. Il riquadro **Segnalibri** si è aggiornato di conseguenza: i segnalibri che erano sulle righe 12 e 21 risultavano elencati come `@line 15` e `@line 24` dopo la modifica. Nella 5.9.8 il riquadro conservava i vecchi numeri di riga. Nella prova il riquadro elencava prima la riga successiva, `@line 21` prima di `@line 12`, e `@line 24` prima di `@line 15`. Il doppio clic su una voce del riquadro non è stato provato dopo una modifica di questo tipo.

Il menu **Cerca** ha gli stessi comandi: **Attiva/disattiva segnalibro**, **Segnalibro precedente**, **Segnalibro successivo** ed **Elimina tutti i segnalibri**. Il menu indica Ctrl+virgola e Ctrl+punto per il segnalibro precedente e successivo. Nella 6.0 ho inviato Ctrl+punto due volte e Ctrl+virgola una volta come sequenze di tasti da uno strumento di test, con il cursore su una riga con un segnalibro e un altro segnalibro più in basso. Il cursore non si è spostato sull'altro segnalibro; i caratteri `.` e `,` sono stati digitati nel file. Non posso dire se i tasti funzionino su una tastiera vera, perché lo strumento di test potrebbe non inviarli come fa una tastiera.
