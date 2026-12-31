# Első lépések

Ez az útmutató létrehoz egy egyparancsos bővítményt, futtatja, és megmutatja, merre érdemes tovább haladni.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Írjon egyszerű kiegészítőt](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Mielőtt hozzákezd {#before-you-start}

Amire szüksége van:

- OpenDevelop 6.0.0 vagy újabb, amely tartalmazza az API-t és a hozzá tartozó összeállítási eszközöket;
- a .NET 11 SDK.

Az OpenDevelop forráskódjára nincs szüksége.

## A projekt létrehozása {#create-the-project}

Az OpenDevelopban válassza a **Fájl > Új > Megoldás** parancsot, majd az **OpenDevelop Extension** sablont. Ez három fájlt hoz létre:

| Fájl | Rendeltetés |
|---|---|
| A projektfájl | Beállítja az `OpenDevelopUseExtensibility` tulajdonságot, és megkeresi a telepített OpenDevelopot, amelyhez az összeállítás készül |
| `ExtensionEntryPoint.cs` | Megadja a bővítmény nevét, verzióját és közzétevőjét |
| `HelloCommand.cs` | Parancs az **Eszközök** menüben |

Kiindulhat a [HelloCommand](../../extensibility/samples/HelloCommand) minta másolatából is. A minták a közös projektbeállításaikat a [Directory.Build.props](../../extensibility/samples/Directory.Build.props) fájlban tartják, ezért másolja le azt a fájlt is.

## A parancs megtekintése {#look-at-the-command}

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

- A `[Contribution]` jelzi az összeállításnak, hogy ez az osztály hozzáad valamit az IDE-hez.
- A `CommandConfiguration` megadja a parancs nevét és megjelenési helyét.
- Az `ExecuteCommandAsync` akkor fut le, amikor a felhasználó a parancsot választja.
- Az `Extensibility` az API minden részéhez vezető út. A `Shell()` az egyik területe.

Nem kell jegyzékfájlt írnia. Az összeállítás a `[Contribution]` osztályokból hozza létre az `.addin` fájlt.

## Futtatás és hibakeresés {#run-and-debug-it}

Nyomja le az **F5** billentyűt az OpenDevelopban. Elindul egy második OpenDevelop, amelyben be van töltve a bővítmény, és saját konfigurációja van, ezért a szokásos beállításai nem változnak. Válassza az **Eszközök > Say Hello** parancsot; a sablon parancsának neve hasonló.

Az IDE nélkül állítsa össze a projektet, és indítsa el az OpenDevelopot a kimeneti mappával:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

Windowson és Linuxon a saját OpenDevelop-példánya elérési útját használja.

## Ha valami nem működik {#if-something-does-not-work}

| Tünet | Ok |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | Az OpenDevelop nem az alapértelmezett helyen van. Állítsa az `OPENDEVELOP_APP_PATH` változót a végrehajtható fájljára. |
| Az összeállítás megtalálja az OpenDevelopot, de az `OpenDevelop.Extensibility` hiányzik | Az az OpenDevelop túl régi. Telepítse a 6.0.0-s vagy újabb verziót. |
| A parancs hiányzik a menüből | Az osztályon nincs `[Contribution]` attribútum, vagy a konfigurációjában nincs elhelyezés. |

## Tovább {#next}

Olvassa el [A bővítmények működése](concepts.md) című lapot, majd a szükséges részről szóló útmutatót.
