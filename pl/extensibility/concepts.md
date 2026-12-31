# Jak działają rozszerzenia

Większość interfejsu API wyjaśnia pięć idei.

## 1. Wkłady są deklarowane, a nie rejestrowane {#1-contributions-are-declared-not-registered}

Rozszerzenie składa się z klas i właściwości statycznych oznaczonych atrybutem `[Contribution]`: poleceń, okien narzędzi, ustawień i tak dalej. Dokładnie jedna klasa dziedziczy po `Extension` i opisuje rozszerzenie jako całość:

```csharp
[Contribution]
public sealed class HelloCommandExtension : Extension
{
	public override ExtensionConfiguration ExtensionConfiguration => new() {
		Metadata = new("OpenDevelop.Samples.HelloCommand", new Version(1, 0), "OpenDevelop", "Hello Command Sample"),
	};
}
```

Pierwszy argument to tożsamość rozszerzenia. Zachowaj tę samą w każdej wersji, ponieważ OpenDevelop używa jej do rozpoznawania aktualizacji.

Kompilacja odczytuje konfiguracje i zapisuje je w manifeście `.addin`. Dzięki temu OpenDevelop może pokazać Twoje elementy menu bez wczytywania Twojego kodu. Ma to jedną konsekwencję: konfiguracja jest obliczana w czasie budowania, więc nie może zależeć od niczego, co jest znane dopiero w czasie działania.

## 2. Rozszerzenie działa we własnym procesie {#2-an-extension-runs-in-its-own-process}

Domyślnie OpenDevelop uruchamia Twoje rozszerzenie w osobnym procesie, gdy po raz pierwszy użyty zostanie któryś z jego wkładów. Jeśli rozszerzenie ulegnie awarii, środowisko IDE działa dalej.

Ustaw `RequiresInProcessHosting = true` w `ExtensionConfiguration` tylko wtedy, gdy potrzebujesz czegoś, co działa wyłącznie w procesie środowiska IDE, na przykład typu projektu lub widoku projektanta. Rezygnujesz wtedy z tej ochrony.

Interfejs API jest w obu przypadkach taki sam.

## 3. Wszystko jest asynchroniczne {#3-everything-is-asynchronous}

Każde wywołanie środowiska IDE zwraca `Task` i przyjmuje `CancellationToken` jako ostatni parametr. Twój kod działa w wątku w tle, nigdy w wątku interfejsu użytkownika środowiska IDE.

- Przekazuj dalej token, który otrzymujesz.
- Nie blokuj za pomocą `.Result` ani `.Wait()`.

## 4. Otrzymujesz migawki, a zmiany wprowadzasz partiami {#4-you-get-snapshots-and-you-change-things-in-batches}

Interfejs API nigdy nie daje Ci żywego obiektu środowiska IDE. Odczytujesz *migawkę*, czyli niezmienną kopię dokumentu lub projektu z jednej chwili. Aby coś zmienić, wysyłasz *partię*, która odwołuje się do migawki:

```csharp
EditResponse response = await editor.EditAsync(
	batch => batch.Replace(view.Document, view.Selection, guid),
	cancellationToken);
```

Jeśli użytkownik coś wpisał po pobraniu migawki, cała partia kończy się niepowodzeniem i niczego nie zmienia. Sprawdź `response.Succeeded`, pobierz nową migawkę i spróbuj ponownie, jeśli ma to sens.

## 5. Ograniczenia są danymi {#5-constraints-are-data}

`EnabledWhen` i `VisibleWhen` decydują, kiedy polecenie jest dostępne. Są to opisy, które środowisko IDE ocenia samo, a nie Twój kod, więc Twoje rozszerzenie nie musi być wczytane:

```csharp
EnabledWhen = ActivationConstraint.ClientContext(ClientContextKey.Shell.ActiveEditorFileName, @"\.cs$")
	& ActivationConstraint.SolutionState(SolutionState.Exists),
```

Łącz ograniczenia za pomocą `&`, `|` i `!`. `ClientContextKey` zawiera listę wartości, które można sprawdzać.

## Obszary interfejsu API {#the-areas-of-the-api}

Wewnątrz wkładu `Extensibility` prowadzi do tych obszarów:

| Obszar | Zastosowanie |
|---|---|
| `Shell()` | Monity, okna dialogowe, wybieranie plików, postęp, schowek, okna narzędzi |
| `Documents()` | Otwieranie, zapisywanie i zamykanie plików oraz zdarzenia dokumentów |
| `Editor()` | Tekst, zaznaczenie i opcje otwartych edytorów oraz edycje |
| `Workspaces()` | [Rozwiązanie i jego projekty](projects.md) |
| `Views()` | Kanały panelu Dane wyjściowe |
| `Languages()` | Diagnostyka i serwery językowe |
| `Settings()` | Odczyt i zapis ustawień |
| `Configuration()` | Dane, które rozszerzenie przechowuje dla siebie |

## Twoje własne usługi {#your-own-services}

Zastąp metodę `InitializeServices` w klasie `Extension`, aby zarejestrować usługi. Wkłady otrzymują je przez konstruktory:

```csharp
protected override void InitializeServices(IServiceCollection serviceCollection)
	=> serviceCollection.AddSingleton<Greeter>();
```

## Wersje {#versions}

Interfejs API ma własną wersję, *wersję kontraktu*, która jest niezależna od wersji OpenDevelop. Nowa wersja pomocnicza tylko dodaje elementy do interfejsu API. Nowa wersja główna może usuwać lub zmieniać jego części. Rozszerzenie działa w każdym OpenDevelop o tej samej wersji głównej i co najmniej tej wersji pomocniczej, z którą zostało zbudowane. W przeciwnym razie OpenDevelop je wyłącza i informuje użytkownika dlaczego. Buduj więc z najstarszą wersją OpenDevelop, którą chcesz obsługiwać.

Ta obietnica nie obejmuje:

- opisanego niżej [eksperymentalnego interfejsu API](#experimental-api)
- własnych klas środowiska IDE, takich jak ta, którą wskazuje `HostContribution`. Są przeznaczone dla rozszerzeń z `RequiresInProcessHosting` i mogą się zmienić w każdej wersji OpenDevelop.
- nazw zapisywanych jako tekst: ścieżek w `CommandPlacement.AtPath` i zasobów obrazów, takich jak `Icons.16x16.FindIcon`. Tam, gdzie to możliwe, używaj `CommandPlacement.KnownPlacements` i `ImageMoniker.KnownValues`.

### Eksperymentalny interfejs API {#experimental-api}

Niektóre typy i składowe nie są objęte obietnicą zgodności. Kompilator zgłasza błąd, gdy ich używasz, a [dokumentacja interfejsu API](../../extensibility/reference/README.md) wymienia je z oznaczeniem **Experimental**:

| Błąd | Co oznacza |
|---|---|
| `ODEXT001` | `OpenDevelop.Extensibility.Designers`, które dodaje projektantów wizualnych. Używają go tylko własni projektanci OpenDevelop, ponieważ jego kształt nadal się zmienia. |
| `ODEXT002` | `OpenDevelop.Extensibility.Hosting` i kilka innych składowych, które implementuje i wywołuje samo środowisko IDE. Rozszerzenia ich nie potrzebują. |
| `ODEXT003` | Własne interfejsy API OpenDevelop, dla których VisualStudio.Extensibility nie ma niczego podobnego. Ich kształt nie jest jeszcze ustalony. |

Mogą się zmienić lub zniknąć w każdej wersji, także pomocniczej. Jeśli chcesz dostarczać projektanta, [zgłoś problem](https://github.com/lextudio/OpenDevelop/issues) i opisz nam, czego potrzebujesz.
