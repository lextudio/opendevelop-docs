---
title: 'SharpDevelop per il .NET attuale: che cosa è cambiato in OpenDevelop'
description: OpenDevelop continua SharpDevelop sul .NET attuale, su Windows, macOS e Ubuntu. Scopri che cosa è rimasto, che cosa è stato sostituito e che cosa sapere prima di passare.
---

# Per chi viene da SharpDevelop

OpenDevelop è un fork di SharpDevelop, creato a luglio 2026 con l'intera cronologia del codice. SharpDevelop stesso non viene più sviluppato. I numeri di versione continuano: la prima versione di OpenDevelop è stata la 5.2, dopo SharpDevelop 5.1.

## Che cosa è rimasto {#what-stayed}

L'ambiente di lavoro con i suoi riquadri, l'editor AvalonEdit, i designer WPF e Windows Forms e un programma che si estende con i componenti aggiuntivi. È sempre gratuito e open source.

## Che cosa è cambiato {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sistemi | Windows | Windows, macOS e Ubuntu; le [altre distribuzioni Linux](../manual/installation.md#supported-systems) sono supportate senza garanzie |
| I tuoi progetti | .NET Framework | Progetti in stile SDK per il .NET attuale |
| C# e Visual Basic | NRefactory | Roslyn |
| Debugger | Uno proprio, per .NET Framework | SharpDbg, per .NET |
| Designer | All'interno dell'IDE | In processi separati, così un errore non arresta l'IDE |
| API per i componenti aggiuntivi | L'albero AddIn | [OpenDevelop.Extensibility](../../extensibility/README.md); l'albero AddIn è deprecato |

## Prima di passare {#before-you-switch}

- Converti prima il progetto di SharpDevelop allo stile SDK e al .NET attuale. OpenDevelop supporta solo i [progetti in stile SDK](../manual/projects.md#sdk-style) e non esegue il debug di programmi .NET Framework.
- Un componente aggiuntivo per SharpDevelop richiede modifiche. Vedi [Passare dall'API dell'albero AddIn](../../extensibility/from-addin-tree.md).

La [storia](../../history/README.md) racconta tutto dall'inizio. Passaggio successivo: [installa OpenDevelop](../manual/installation.md).
