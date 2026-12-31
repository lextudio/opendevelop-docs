# Primii pași

Acest ghid creează o extensie cu o singură comandă, o rulează și arată ce urmează.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Scrieți un supliment simplu](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Înainte de a începe {#before-you-start}

Aveți nevoie de:

- OpenDevelop 6.0.0 sau mai nou, care conține API-ul și instrumentele de compilare pentru el;
- SDK-ul .NET 11.

Nu aveți nevoie de codul sursă al OpenDevelop.

## Creați proiectul {#create-the-project}

În OpenDevelop, alegeți **Fișier > Nou > Soluție** și selectați șablonul **OpenDevelop Extension**. Acesta creează trei fișiere:

| Fișier | Scop |
|---|---|
| Fișierul de proiect | Setează `OpenDevelopUseExtensibility` și găsește OpenDevelop instalat, față de care să compileze |
| `ExtensionEntryPoint.cs` | Numește extensia, versiunea ei și editorul ei |
| `HelloCommand.cs` | O comandă în meniul **Instrumente** |

Puteți porni și de la o copie a exemplului [HelloCommand](../../extensibility/samples/HelloCommand). Exemplele își păstrează setările de proiect comune în [Directory.Build.props](../../extensibility/samples/Directory.Build.props), așa că copiați și acel fișier.

## Priviți comanda {#look-at-the-command}

```csharp
[Contribution]
public sealed class SayHelloCommand : Command
{
	public override CommandConfiguration CommandConfiguration => new("Say Hello") {
		Placements = [CommandPlacement.KnownPlacements.ToolsMenu],
	};

	public override async Task ExecuteCommandAsync(IClientContext context, CancellationToken cancellationToken)
	{
		string document = await context.GetActiveDocumentPathAsync(cancellationToken) ?? "none";
		await Extensibility.Shell().ShowPromptAsync("Active document: " + document, PromptOptions.OK, cancellationToken);
	}
}
```

- `[Contribution]` îi spune compilării că această clasă adaugă ceva la IDE.
- `CommandConfiguration` spune cum se numește comanda și unde apare.
- `ExecuteCommandAsync` rulează când utilizatorul alege comanda.
- `Extensibility` este calea către fiecare parte a API-ului. `Shell()` este una dintre zonele sale.

Nu trebuie să scrieți niciun manifest. Compilarea creează fișierul `.addin` din clasele `[Contribution]`.

## Rulați-o și depanați-o {#run-and-debug-it}

Apăsați **F5** în OpenDevelop. Pornește un al doilea OpenDevelop, cu extensia încărcată și cu o configurație proprie, așa că setările obișnuite nu sunt afectate. Alegeți **Instrumente > Say Hello**; comanda șablonului are un nume asemănător.

Fără IDE, compilați proiectul și porniți OpenDevelop cu folderul de ieșire:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Pe Windows și Linux, folosiți calea propriului OpenDevelop.

## Dacă ceva nu funcționează {#if-something-does-not-work}

| Simptom | Cauză |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop nu se află în locația implicită. Setați `OPENDEVELOP_APP_PATH` la executabilul său. |
| Compilarea găsește OpenDevelop, dar nu și `OpenDevelop.Extensibility` | Acel OpenDevelop este prea vechi. Instalați 6.0.0 sau mai nou. |
| Comanda lipsește din meniu | Clasa nu are atributul `[Contribution]` sau configurația ei nu are nicio plasare. |

## Pasul următor {#next}

Citiți [Cum funcționează extensiile](concepts.md), apoi ghidul pentru partea de care aveți nevoie.
