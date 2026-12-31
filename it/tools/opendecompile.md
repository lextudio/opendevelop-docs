# OpenDecompile {#opendecompile}

OpenDecompile apre assembly .NET e li mostra come C#. È il componente aggiuntivo del decompilatore di OpenDevelop da solo, senza l'IDE. Leggi prima [Strumenti autonomi](README.md) per sapere in che stato è: è stato compilato e provato solo su macOS con Apple silicon, e non c'è ancora nulla da scaricare. L'icona viene da [Project Roma](https://github.com/lextudio/project-roma), con licenza MIT.

## Che cosa puoi fare {#what-you-can-do}

- Aprire un assembly ed esplorarlo nel riquadro **Assembly**.
- Cercarvi nel riquadro **Cerca** e trovare dove viene usato qualcosa nel riquadro **Analizza**.
- Leggere il codice decompilato nell'editor.
- Usare i menu **File**, **Visualizza** e **Finestra** del decompilatore.
- Scegliere la lingua dell'interfaccia. Segue il sistema, come nell'IDE, e ha le stesse lingue.

Funziona come ILSpy: gli assembly sono un albero in un riquadro proprio. Nell'IDE sono invece progetti, ma le funzioni sono le stesse. [Usare OpenDevelop al posto di ILSpy](../manual/ilspy.md) le descrive.

## Che cosa non ha {#what-it-does-not-have}

Non ci sono progetti, compilazioni né debugger. L'editor di testo c'è solo per mostrare il codice.

## Non provato {#not-tried}

- Windows e Linux.
- Tutto ciò che [quella pagina](../manual/ilspy.md#not-tried) elenca come non provato.
