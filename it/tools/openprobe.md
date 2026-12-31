# OpenProbe {#openprobe}

OpenProbe esegue il profiling di programmi .NET. È il componente aggiuntivo Profiler di OpenDevelop da solo, senza l'IDE. Leggi prima [Strumenti autonomi](README.md) per sapere in che stato è: è stato compilato e provato solo su macOS con Apple silicon, e non c'è ancora nulla da scaricare.

## Che cosa puoi fare {#what-you-can-do}

- **Profila programma:** avvia un programma, con i suoi argomenti e la cartella di lavoro, e registralo dalla prima istruzione. Il programma è un eseguibile, un app host o una `.dll` .NET. Scegli il profiling della **CPU** o delle **allocazioni**. Ora anche l'IDE ha questo comando, in **Analisi > Profiler**.
- **Collegati a un processo in esecuzione,** per il profiling della CPU o delle allocazioni.
- Usa una **porta di diagnostica** per attendere un programma che avvii tu.
- Acquisisci uno **snapshot dell'heap** o un **dump di memoria** di un processo.
- Apri file `.nettrace`, `.gcdump` e di dump, e leggili con Informazioni dettagliate.

## Che cosa non ha {#what-it-does-not-have}

I comandi che richiedono un progetto o il debugger sono nascosti in OpenProbe. Nell'IDE, **Profile Selected Tests** ne è un esempio.

## Non provato {#not-tried}

- Windows e Linux.
- Questa pagina non dice di quali programmi e runtime può eseguire il profiling. Non l'ho testato per questa pagina.

## Vedi anche {#see-also}

- [Componenti aggiuntivi extra](../manual/extra-addins.md): il Profiler nell'IDE e che cosa funziona lì.
