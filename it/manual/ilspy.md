# Usare OpenDevelop al posto di ILSpy

[ILSpy](https://github.com/icsharpcode/ILSpy) è il decompilatore .NET open source. OpenDevelop ne include il motore e la maggior parte delle funzioni nell'IDE, quindi puoi studiare una libreria compilata senza un altro programma.

Inizia da [Leggere un assembly senza il suo codice sorgente](assemblies.md): spiega come aprire un assembly, leggerne il codice e salvarlo. Questa pagina riguarda le funzioni che conosci da ILSpy.

<a id="open-an-assembly"></a><a id="read-the-code"></a>

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Per seguire i passaggi nell’IDE, usa una guida passo passo: [Guarda dentro il codice senza sorgente](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Che cosa è cambiato di posto nella 6.0 {#moved}

Prima della 6.0, il decompilatore di OpenDevelop aveva un proprio riquadro **Assembly**. Ora:

| In ILSpy e prima della 6.0 | Dalla 6.0.0 |
|---|---|
| L'albero degli assembly | Il riquadro **Progetti**. Ogni assembly è un progetto di sola lettura |
| Spazi dei nomi, tipi e membri nell'albero | [Sotto l'assembly](assemblies.md#find-a-type) nel riquadro **Progetti** |
| Tipi di base e derivati nell'albero | Sotto ogni tipo. Anche **Trova simboli di base** e **Trova simboli derivati** nel menu dell'editor |
| **Metadata**, **Riferimenti** e **Risorse** | Sotto l'assembly nel riquadro **Progetti** |
| Il menu di un assembly | Il menu dell'assembly nel riquadro **Progetti** |
| I riquadri **Cerca** e **Analizza** | Gli stessi riquadri |

La barra degli strumenti del decompilatore contiene la ricerca, gli elenchi di assembly, il linguaggio, la versione di C# e **Opzioni**. **Finestra > Applica layout finestra > Layout decompilatore** mette il riquadro **Cerca** sopra il codice e il riquadro **Analizza** sotto.

## Cercare {#search}

Scegli il pulsante di ricerca nella barra degli strumenti del decompilatore e digita un nome. Un prefisso restringe la ricerca:

| Prefisso | Trova |
|---|---|
| `t:` | tipi, ad esempio `t:JsonConvert` |
| `m:` | membri |
| `n:` | spazi dei nomi |
| `a:` | assembly |
| `c:` | costanti |
| `/.../` | nomi che corrispondono a un'espressione regolare |
| `inassembly:` e `innamespace:` | solo in quell'assembly o spazio dei nomi |

Per l'ultima riga non è necessario digitare: fai clic con il pulsante destro nel codice e scegli **Limita la ricerca a questo assembly** o **Limita la ricerca a questo spazio dei nomi**. Un doppio clic su un risultato apre il file del progetto nel punto giusto.

La ricerca copre gli assembly aperti. Per includere le librerie usate da un assembly, fai clic con il pulsante destro sull'assembly e scegli **Carica dipendenze**.

## Leggere l'IL {#read-il}

Fai clic con il pulsante destro su un tipo o metodo nel codice e scegli **Mostra IL**. Per un metodo, **Mostra IL con C#** inserisce anche le istruzioni C# tra le istruzioni IL.

Anche l'elenco dei linguaggi nella barra degli strumenti del decompilatore ha **C#**, **IL** e **IL with C#**. Vale per ciò che il decompilatore mostra da sé; i file di un progetto restano in C#.

## Scoprire dove viene usato qualcosa {#find-where-something-is-used}

Fai clic con il pulsante destro su un tipo o membro nel codice e scegli **Analizza**. Il riquadro **Analizza** mostra gruppi come **Used By**, **Uses**, **Implements** e **Implemented By**; quali dipende da ciò che hai scelto. Apri un gruppo per eseguire la sua ricerca. Il gruppo mostra poi il numero di risultati e il tempo, ad esempio **Used By (3 in 57ms)**. Un gruppo che non trova nulla resta vuoto e non mostra alcun numero.

Un doppio clic su un risultato apre il codice. Per togliere un simbolo dal riquadro, fai clic con il pulsante destro su di esso e scegli **Rimuovi**.

## Metadati e risorse {#metadata}

Apri l'assembly nel riquadro **Progetti**. **Metadata** contiene le intestazioni e le tabelle del file, e ciascuna si apre come griglia. **Riferimenti** dice da quale file è stata caricata ogni libreria. **Risorse** contiene i file incorporati.

Una risorsa XAML compilata (`.baml`) si apre come XAML, anche su macOS e Linux. Lì il .NET SDK fornisce gli assembly di riferimento di Microsoft per WPF, e la prima volta può scaricarli da NuGet. Serve il .NET SDK, ma non la rete: senza gli assembly di riferimento lo XAML si apre comunque, solo con più parole dell'originale.

Per salvare ciò che mostra un elemento, fai clic con il pulsante destro su di esso e scegli **Salva codice**. Per più riferimenti selezionati, **Decompila in una nuova scheda** li mostra in un unico documento.

**Salva codice** nel menu di una risorsa `.baml` salva il file compilato, non lo XAML. Salva l'assembly come progetto per ottenere i file `.xaml`.

## Altro nel menu di un assembly {#assembly-menu}

| Voce di menu | Che cosa fa |
|---|---|
| **Confronta con** | Confronta l'assembly con un altro file. Per due assembly aperti, selezionali entrambi e scegli **Confronta** |
| **Crea diagramma** | Scrive un diagramma dei tipi come pagina web |
| **Genera PDB portabile** | Scrive i simboli per un assembly che non ne ha |
| **Seleziona PDB** | Usa il PDB che scegli, e le variabili locali ne ricevono i nomi |
| **Imposta framework di destinazione** e **Reimposta framework di destinazione** | Indica per quale framework vengono cercati i riferimenti dell'assembly |
| **Estrai tutte le voci del pacchetto** | Scrive in una cartella i file contenuti in un programma a file singolo. **Extract package entry** ne scrive uno |
| **Apri la cartella del file in Esplora file** e **Apri nel terminale** | Vanno alla cartella del file |
| **Ricarica** | Rilegge il file, ad esempio dopo una compilazione |

## Elenchi di assembly e opzioni {#toolbar}

Un elenco di assembly è un insieme con nome di assembly aperti. Scegline uno nella barra degli strumenti del decompilatore e OpenDevelop chiude gli assembly che non ne fanno parte. **Gestisci elenchi di assembly** aggiunge e rimuove elenchi.

**Opzioni** apre **Strumenti > Opzioni** alla pagina **Decompilatore**.

## Opzioni del decompilatore {#options}

**Strumenti > Opzioni > Decompilatore** contiene la versione di C# e tutte le opzioni del decompilatore, in gruppi in base alla versione di C# che ha introdotto la funzionalità, seguiti da altri gruppi. Digita nella casella **Filtro** per trovare un'opzione. **Ripristina valori predefiniti** inserisce nella pagina i valori predefiniti del decompilatore, e **OK** li memorizza. Dopo **OK**, gli assembly aperti vengono decompilati di nuovo.

**Strumenti > Opzioni > Decompilatore > Visualizzazione** contiene:

- **Rientro**: tabulazioni o spazi, dimensione della tabulazione e del rientro;
- **Opzioni di visualizzazione della decompilazione**: informazioni dai simboli di debug, offset e byte grezzi prima di ogni istruzione e blob degli attributi personalizzati decodificati;
- **Opzioni della visualizzazione struttura**: token dei metadati, tabelle di metadati vuote e spazi dei nomi annidati;
- **Altre opzioni**: ordinamento dei risultati di ricerca per pertinenza.

Numeri di riga, ritorno a capo automatico e impostazioni simili di ILSpy non ci sono. Il codice decompilato si apre nell'editor dell'IDE, che ha opzioni proprie.

## Scegliere la lingua dell'interfaccia {#language}

OpenDevelop prende la lingua dal sistema; puoi anche sceglierla in **Strumenti > Opzioni**. Le funzioni del decompilatore la seguono. Le traduzioni sono automatiche e nessun madrelingua le ha riviste.

## Non provato {#not-tried}

Ho provato le funzioni su macOS e Linux, soprattutto tramite l'automazione dell'IDE. Non provati: i pulsanti per gli elenchi di assembly e le tabelle dei metadati su Windows.

## Vedi anche {#see-also}

- [Leggere un assembly senza il suo codice sorgente](assemblies.md)
- [Fare il debug di codice senza sorgente](debugging.md#decompiled-code)
