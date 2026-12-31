# Pierwsze kroki

Ten przewodnik tworzy rozszerzenie z jednym poleceniem, uruchamia je i pokazuje, dokąd przejść dalej.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Napisz prosty dodatek](../manual/walkthroughs/first-extension.md).
<!-- /walkthroughs -->

## Zanim zaczniesz {#before-you-start}

Potrzebujesz:

- OpenDevelop 6.0.0 lub nowszego, który zawiera interfejs API i narzędzia do budowania;
- zestawu .NET 11 SDK.

Kod źródłowy OpenDevelop nie jest potrzebny.

## Tworzenie projektu {#create-the-project}

W OpenDevelop wybierz polecenie **Plik > Nowy > Rozwiązanie** i wskaż szablon **OpenDevelop Extension**. Tworzy on trzy pliki:

| Plik | Przeznaczenie |
|---|---|
| Plik projektu | Ustawia `OpenDevelopUseExtensibility` i znajduje zainstalowany OpenDevelop, z którym ma budować |
| `ExtensionEntryPoint.cs` | Nadaje nazwę rozszerzeniu, jego wersji i wydawcy |
| `HelloCommand.cs` | Polecenie w menu **Narzędzia** |

Możesz też zacząć od kopii przykładu [HelloCommand](../../extensibility/samples/HelloCommand). Przykłady przechowują wspólne ustawienia projektów w pliku [Directory.Build.props](../../extensibility/samples/Directory.Build.props), więc skopiuj także ten plik.

## Przyjrzyj się poleceniu {#look-at-the-command}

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

- `[Contribution]` informuje kompilację, że ta klasa dodaje coś do środowiska IDE.
- `CommandConfiguration` określa, jak nazywa się polecenie i gdzie się pojawia.
- `ExecuteCommandAsync` działa, gdy użytkownik wybierze polecenie.
- `Extensibility` to droga do każdej części interfejsu API. `Shell()` to jeden z jego obszarów.

Nie trzeba pisać manifestu. Kompilacja tworzy plik `.addin` z Twoich klas `[Contribution]`.

## Uruchamianie i debugowanie {#run-and-debug-it}

Naciśnij **F5** w OpenDevelop. Uruchomi się drugi OpenDevelop z wczytanym Twoim rozszerzeniem i własną konfiguracją, więc Twoje zwykłe ustawienia pozostaną nietknięte. Wybierz polecenie **Narzędzia > Say Hello**; polecenie z szablonu ma podobną nazwę.

Bez środowiska IDE zbuduj projekt i uruchom OpenDevelop z folderem wyjściowym:

```bash
dotnet build
/Applications/OpenDevelop.app/Contents/MacOS/OpenDevelop -addindir:"$PWD/bin/Debug" -configdir:"$PWD/obj/od-config"
```

W systemach Windows i Linux użyj ścieżki własnego OpenDevelop.

## Jeśli coś nie działa {#if-something-does-not-work}

| Objaw | Przyczyna |
|---|---|
| `No OpenDevelop with the Addin SDK was found` | OpenDevelop nie znajduje się w domyślnej lokalizacji. Ustaw `OPENDEVELOP_APP_PATH` na jego plik wykonywalny. |
| Kompilacja znajduje OpenDevelop, ale nie `OpenDevelop.Extensibility` | Ten OpenDevelop jest za stary. Zainstaluj 6.0.0 lub nowszy. |
| W menu brakuje polecenia | Klasa nie ma atrybutu `[Contribution]` albo jej konfiguracja nie ma miejsca. |

## Dalej {#next}

Przeczytaj stronę [Jak działają rozszerzenia](concepts.md), a potem przewodnik po potrzebnej części.
