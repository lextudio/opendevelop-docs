---
title: 'Strumenti di OpenDevelop: app autonome basate sull''IDE'
description: OpenWharf, OpenDecompile e OpenProbe sono app con un solo scopo che eseguono un'estensione di OpenDevelop senza l'IDE. Questa pagina dice che cos'è ciascuna e in che stato si trova.
---

# Strumenti autonomi {#standalone-tools}

OpenWharf, OpenDecompile e OpenProbe sono piccole app, ciascuna per un compito. Ognuna è un componente aggiuntivo di OpenDevelop che si carica anche nell'IDE, avviato per conto proprio, con nome e icona propri e solo le finestre che gli servono. Non serve l'IDE, e le app non condividono le impostazioni con esso.

| App | Che cosa fa |
|---|---|
| [OpenWharf](openwharf.md) | Gestisce contenitori, immagini, volumi e reti e modifica Dockerfile e file Compose |
| [OpenDecompile](opendecompile.md) | Apre assembly .NET e li legge come C#, come in ILSpy |
| [OpenProbe](openprobe.md) | Esegue il profiling di un programma .NET, acquisisce snapshot dell'heap e dump di memoria e apre le acquisizioni |

## Stato di queste app {#state-of-these-apps}

Queste app sono nuove e le ho eseguite solo in locale:

- Sono state compilate e provate solo su macOS con Apple silicon. Windows e Linux non sono stati provati.
- Nessuna release le compila ancora e non c'è nulla da scaricare. Questa pagina lo dirà quando cambierà.
- Una build occupa circa 180-200 MB non compressa, perché ogni app porta il proprio runtime .NET. Compressa, è di circa 50 MB.

Le stesse funzionalità sono in OpenDevelop 6.0, come componenti aggiuntivi. Le pagine [Evidenziazione e completamento dei Dockerfile](../manual/dockerfile.md), [Usare OpenDevelop al posto di ILSpy](../manual/ilspy.md) e [Componenti aggiuntivi extra](../manual/extra-addins.md) le descrivono lì.

## Come sono fatte {#how-they-are-made}

Un'app di questo tipo è la finestra di OpenDevelop con il suo caricatore di componenti aggiuntivi e un file di prodotto, che indica l'app, la sua icona e le parti dell'IDE che mostra. Le funzionalità vengono dall'estensione, la stessa che carica l'IDE. La progettazione è descritta in [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) ed è sperimentale. La finestra Informazioni di ogni app indica OpenDevelop come host.
