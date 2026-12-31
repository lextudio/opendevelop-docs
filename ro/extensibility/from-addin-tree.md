# Trecerea de la API-ul arborelui AddIn

Până la versiunea 5.9.8, suplimentele OpenDevelop foloseau API-ul moștenit de la SharpDevelop: un fișier `.addin` scris manual, care plasează clase precum `AbstractMenuCommand` în arborele AddIn. OpenDevelop 6.0.0 îl înlocuiește cu `OpenDevelop.Extensibility` și îl marchează ca depreciat.

Depreciat înseamnă că aceste clase încă există în 6.0.0 și că compilatorul raportează avertismentul `OD0001` acolo unde le folosiți. Nu începeți un supliment nou cu ele și planificați mutarea celor existente.

Alte câteva tipuri vechi au dispărut. 6.0.0 a eliminat 49 de tipuri publice ale ansamblului `ICSharpCode.SharpDevelop` pe care nu le foloseau nici OpenDevelop, nici suplimentele sale, cum ar fi un motor NuGet nefolosit și părți din vechiul model de clase. Un supliment care folosește unul dintre ele nu se mai compilează cu 6.0.0. Nu au un înlocuitor direct; căutați sarcina în tabelul de mai jos.

## Ce înlocuiește ce {#what-replaces-what}

| API-ul arborelui AddIn | OpenDevelop.Extensibility |
|---|---|
| Un fișier `.addin` scris manual | Clase `[Contribution]`; compilarea creează fișierul |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` și `<Condition>` | [`ActivationConstraint`](concepts.md#5-constraints-are-data) cu `ClientContextKey` |
| `IDoozer` | Fără echivalent direct. `HostContribution` acoperă unele puncte de extensie ale IDE-ului, numai în proces. |
| O comandă care pornește odată cu IDE-ul | `RunAtStartup` în `CommandConfiguration` |
| Un panou | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Un panou de opțiuni | [Setări](settings.md) sau `OptionsPage` pentru o pagină proprie |

Și clasele de servicii statice sunt depreciate. `Extensibility` funcționează în ambele modele de găzduire. Codul care rulează în procesul IDE-ului și nu are la îndemână `Extensibility` poate folosi obiectele de serviciu din `SD`, care nu sunt depreciate.

| Clasă statică | Într-o parte de extensie | În proces, fără `Extensibility` |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | Un `Setting`, citit prin `Extensibility.Settings()` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` și celelalte comenzi de compilare | `Workspaces().BuildAsync`, `RebuildAsync` sau `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` sau `RunAsync` | `SD.Debugger` |

## Mutați în doi pași {#move-in-two-steps}

Nu trebuie să rescrieți totul deodată.

1. **Schimbați mai întâi contribuțiile.** Înlocuiți fișierul `.addin` și clasele de comenzi și setați `RequiresInProcessHosting = true` în `ExtensionConfiguration`. Extensia continuă să ruleze în procesul IDE-ului, unde codul existent poate folosi serviciile IDE-ului.
2. **Apoi părăsiți procesul IDE-ului.** Înlocuiți apelurile către serviciile IDE-ului cu `Extensibility` și eliminați `RequiresInProcessHosting`. Săriți peste acest pas dacă aveți nevoie de ceva care funcționează numai în proces.

## La ce să fiți atenți {#what-to-watch-for}

- **Fire de execuție:** `ExecuteCommandAsync` rulează pe un fir de execuție din fundal. Comenzile vechi rulau pe firul de execuție al interfeței. Comenzile din proces care lucrează cu obiectele proprii ale IDE-ului pot deriva din `MainThreadCommand`.
- **Comenzile rapide ale utilizatorului:** o comandă rapidă pe care un utilizator a modificat-o aparține numelui complet al clasei comenzii. Păstrați acel nume pentru a păstra comanda rapidă.
- **Id-urile elementelor:** dacă alte suplimente își plasează elementele lângă ale dumneavoastră, păstrați vechiul id cu `ItemId`.
- **Identitate:** păstrați identitatea vechiului manifest ca prim argument al `ExtensionMetadata`, astfel încât utilizatorii să primească o actualizare, nu un al doilea supliment.
- **Versiuni mai vechi ale IDE-ului:** suplimentul portat nu rulează pe 5.9.8 sau mai vechi. Lăsați disponibilă ultima lansare veche pentru acei utilizatori.
