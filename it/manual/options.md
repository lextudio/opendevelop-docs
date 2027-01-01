# La finestra Opzioni

**Strumenti > Opzioni** apre la finestra con le impostazioni di OpenDevelop. Un albero a sinistra elenca le pagine, raggruppate in categorie, e la pagina selezionata viene mostrata a destra. In questo manuale, **Strumenti > Opzioni > Editor di testo > Generale** significa: apri la finestra, seleziona **Editor di testo**, poi **Generale**.

Le pagine visibili dipendono dal tuo sistema e dai [componenti aggiuntivi](addins.md) che hai. **macOS Window**, ad esempio, c'è solo su macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Scopri OpenDevelop](walkthroughs/know-the-ide.md).
<!-- /walkthroughs -->

## Generale {#general}

| Pagina | Che cosa imposta |
|---|---|
| **Lingua dell'interfaccia utente** | La lingua di menu e finestre. Da 6.0.1, nell'elenco ogni lingua ha il proprio nome. Dalla versione 6.0.2, un [pulsante nella riga dei menu](installation.md#language-of-the-ide) offre la stessa scelta. |
| **Aspetto** | Lo stile visivo, la barra di stato e le barre degli strumenti, e la posizione delle schede dei documenti. |
| **Tema dell'IDE** | Il tema chiaro, scuro o blu delle finestre. Vedi [Tipi di carattere, colori e temi](appearance.md). |
| **Tastiera** | Le scorciatoie e, da 6.0.1, lo schema di tasti. Vedi [Scorciatoie da tastiera](shortcuts.md). |
| **Progetti e soluzioni** | Come vengono compilati i progetti. Vedi [Compilazione](building.md#build-options). |
| **.NET SDK** | L'SDK che compila, esegue il debug e testa i tuoi progetti. Vedi [Installare OpenDevelop](installation.md#choose-the-net-sdk). |
| **Carica/Salva** | Caricamento dei dati utente, rilevamento delle modifiche fatte fuori dall'IDE, codifica predefinita dei file e se i file eliminati vanno nel [cestino](projects.md#delete). |
| **Finestra di output** | Il formato, il ritorno a capo automatico e il tipo di carattere del riquadro **Output**. |
| **Elenco attività** | I tag dei commenti raccolti dal riquadro **Elenco attività**. |
| **Aggiornamenti** | La ricerca di versioni più recenti. Vedi [Installare OpenDevelop](installation.md#updates). |

Una nuova **Lingua dell'interfaccia utente** si applica senza riavvio alla barra dei menu, ai titoli dei riquadri, alla barra di stato, al visualizzatore assembly e al riquadro **Chat**. Ho alternato inglese, cinese semplificato e giapponese su macOS. Alcuni testi mantengono la vecchia lingua fino al riavvio, come il messaggio della Modalità con restrizioni già mostrato nella barra di stato e il totale nel riquadro **Unit test**.

**macOS Window** e **Terminale** sono descritte in [Tipi di carattere, colori e temi](appearance.md). La categoria contiene anche **Funzionalità in anteprima**.

## Codice {#coding}

**Generazione del codice**, **Modifica intestazioni standard** e **Modelli di codice**. I modelli sono descritti in [Modificare il codice](editor.md#code-templates).

## Editor di testo {#text-editor}

**Completamento del codice**, **Generale**, **Indicatori e righelli** e **Caratteristiche** sono descritte in [Modificare il codice](editor.md#display-options). **Tema di sintassi** ed **Evidenziazione** sono descritte in [Tipi di carattere, colori e temi](appearance.md). La categoria contiene anche **Tipi di carattere e colori**, **Opzioni XML**, **Schemi XML** ed **Editor WPF**.

## Strumenti {#tools}

**Firma iOS**, **Firma Android** e **Firma Windows** conservano team, chiavi e certificati. Vedi [Pubblicare un programma](publishing.md#signing) e [Firmare un'app iOS](ios-apps.md#sign-the-app).

**Strumenti esterni** elenca i programmi che avvii da OpenDevelop. **Riferimenti a servizi** imposta il percorso dello strumento che crea i riferimenti a servizi. **Unit test** contiene le opzioni del [riquadro Unit test](unit-testing.md).

## Gestione pacchetti {#package-management}

**Generale** e **Origini pacchetti**. Vedi [Compilazione](building.md#packages).

## Componenti aggiuntivi {#addins}

**Generale** e **Repository attendibili**. Vedi [Componenti aggiuntivi](addins.md).

## Debug {#debugging}

**Generale** può applicare le modifiche di Hot Reload a ogni salvataggio; vedi [Debug](debugging.md#change-code-while-it-runs). La categoria contiene anche **Simboli**.

## Designer e controllo delle versioni {#designers-and-version-control}

**Progettazione Windows Forms** ha le pagine **Generale**, **Opzioni della griglia** e **Modello di localizzazione**. **Superficie della finestra di progettazione** contiene le opzioni del designer WPF, e **Git AddIn** quelle dei comandi Git. Vedi [Designer visuali](designers.md) e [Git](git.md).
