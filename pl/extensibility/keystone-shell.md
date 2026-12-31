# Keystone Shell: produkty zbudowane na hoście OpenDevelop {#keystone-shell-products-built-on-the-opendevelop-host}

Keystone Shell to eksperyment, który przycina OpenDevelop do samodzielnych produktów. Produkt to okno OpenDevelop i moduł wczytujący dodatki, z własną nazwą i ikoną, tylko tymi częściami środowiska IDE, których potrzebuje, oraz jednym lub kilkoma rozszerzeniami. Visual Studio miało ten sam pomysł w swojej izolowanej powłoce. „Keystone Shell” to nazwa kodowa, podobnie jak samo Keystone.

Ta strona wyjaśnia, jak to działa i dlaczego. Nie mówi, jak zbudować produkt, ponieważ nie ma jeszcze do tego zestawu SDK.

::: warning Stan
Standard jest wersją roboczą i w okresie 6.x ma charakter eksperymentalny. Istnieją trzy produkty ([OpenWharf](../tools/openwharf.md), [OpenDecompile](../tools/opendecompile.md) i [OpenProbe](../tools/openprobe.md)), a ja zbudowałem je i wypróbowałem tylko lokalnie w systemie macOS z procesorem Apple silicon. Nic nie jest do pobrania, a systemów Windows i Linux nie wypróbowano.
:::

## Pomysł {#the-idea}

Część tego, co robi OpenDevelop, przydaje się bez otaczającego go środowiska IDE: zarządzanie kontenerami, czytanie skompilowanej biblioteki, profilowanie programu. Zamiast pisać dla każdego z nich drugą aplikację, używa się tego samego rozszerzenia, które wczytuje środowisko IDE. Produkt dodaje tylko nazwę, ikonę i listę.

Wynikają z tego cztery reguły:

- **Jedno rozszerzenie, dwa domy.** Produkt nie zawiera kodu funkcji. Jego funkcje znajdują się w rozszerzeniach, które bez zmian wczytują się także w środowisku IDE, a rozszerzenie nigdy nie pyta, w którym produkcie działa. Pyta, czy dana możliwość jest dostępna.
- **Tylko Keystone.** Rozszerzenia w produkcie używają wyłącznie [interfejsu API Keystone](concepts.md). Stary system dodatków odsłania wnętrze hosta, a standard zbudowany na nim by je zamroził.
- **Części na życzenie.** Produkt pokazuje okna hosta, które wymienia, i nic więcej. Część, którą doda późniejszy host, jest wyłączona w istniejących produktach, więc aktualizacja hosta nigdy nie dodaje do nich menu.
- **Brak wspólnego stanu.** Produkt ma własny folder ustawień, własną tożsamość pojedynczej instancji, własny folder tymczasowy i własny identyfikator pakietu w macOS. Nigdy nie odczytuje ani nie zapisuje ustawień OpenDevelop, więc oba mogą działać obok siebie.

## Czym jest produkt {#what-a-product-is}

Produkt to folder z plikiem `product.json` w katalogu głównym aplikacji. Host odczytuje go przed wszystkim innym, także przed ekranem powitalnym. Bez niego host jest OpenDevelop.

```json
{
  "schema": 1,
  "id": "com.lextudio.openwharf",
  "name": "OpenWharf",
  "version": "1.0.0",
  "publisher": "LeXtudio",
  "icon": "product.png",
  "workspace": "folder",
  "parts": [ "editor", "folders", "terminal", "options", "themes" ],
  "extensions": [ "ICSharpCode.ContainerManager" ]
}
```

- `id` to nazwa w odwróconym układzie DNS. Pochodzą od niej folder ustawień, tożsamość pojedynczej instancji i identyfikator pakietu, więc nigdy się nie zmienia.
- `name`, `version`, `publisher` i `icon` są używane na pasku tytułu, w menu macOS, w oknach komunikatów i w oknie „O programie”. Nie ma nazwy zastępczej: produkt bez niej się nie zbuduje.
- `extensions` wymienia dokładnie te rozszerzenia, które się wczytują. Wszystko inne w folderze jest ignorowane.
- `workspace` to największy obszar roboczy, jaki produkt może otworzyć: `none`, `folder` lub `solution`. Host nie przyjmuje jeszcze `solution`.
- `updates` jest opcjonalne. Bez niego produkt nigdy nie sprawdza aktualizacji i nigdy nie korzysta z kanału OpenDevelop.

## Części {#parts}

Część to nazwany fragment okien samego hosta. Produkt wymienia części, nigdy ścieżki menu ani nazwy klas, więc host może swobodnie przenosić swoje menu i panele. Pierwsza wersja ma następujące:

| Część | Co dodaje |
|---|---|
| (zawsze) | Okno, pasek stanu oraz menu Plik > Zakończ, Widok, Okna i Pomoc > O programie |
| `options` | Narzędzia > Opcje |
| `themes` | Wybór motywu. Bez tej części produkt dostosowuje się do systemu |
| `terminal` | Panel Terminal |
| `output` | Panel Dane wyjściowe |
| `editor` | Dokumenty tekstowe oraz menu Edycja, Format i Szukaj |
| `folders` | Otwórz folder, Widok folderu i Zaufanie obszaru roboczego. Wymaga `editor` |
| `decompiler` | Przeglądarka zestawów i dekompilator dodatku ILSpy z własnymi elementami menu ILSpy. Wymaga `editor` |

`properties`, `errors`, `projects` i `debugger` także są wymienione w standardzie, ale host jeszcze ich nie implementuje. Nazwa, której host nie zna, zatrzymuje uruchamianie z komunikatem.

Menu bez elementów nie jest pokazywane. Menu, do którego wymienione rozszerzenie dodaje elementy, jest pokazywane, nawet jeśli to menu hosta, którego produkt w przeciwnym razie by nie miał, jak Analiza w OpenProbe.

## Co wczytuje host {#what-the-host-loads}

Host wczytuje tylko dodatki stojące za wymienionymi częściami oraz wymienione rozszerzenia. Trzy dodatki należące do samego hosta są filtrowane według części. To, co dodaje rozszerzenie, jest jego sprawą.

Rozszerzenie może zależeć od dodatku należącego do części, którą produkt pomija. Profiler zależy na przykład od dodatku testów jednostkowych ze względu na polecenie **Profiluj wybrane testy**. Host wczytuje wtedy rozszerzenie bez tego dodatku i pomija odwołania do niego. Nazywa się to zniesioną zależnością. Polecenia, które potrzebują brakującej części, muszą być ukryte.

## Zapytanie o część {#asking-for-a-part}

Rozszerzenie, które używa nieobecnej części, otrzymuje wyjątek `ExtensibilityUnavailableException` z nazwą tej części. Nigdy nie jest to ciche nic. Aby ukryć polecenie w produkcie, któremu brakuje części, użyj ograniczenia aktywacji:

```csharp
[Contribution]
public static CommandContribution ProfileTests => new(...) {
	VisibleWhen = ActivationConstraint.ShellPart("projects"),
};
```

Odczytuje ono wartość kontekstu `Shell.AbsentParts`, która wymienia części pomijane przez produkt. W środowisku IDE są wszystkie części, więc polecenie pokazuje się jak dotąd. `ShellPart` to własny interfejs API OpenDevelop bez odpowiednika w modelu rozszerzalności Visual Studio, więc jest eksperymentalny i ma diagnostykę `ODEXT003`.

## Dlaczego są duże {#why-they-are-big}

Zbudowany dotąd produkt ma od 180 do 200 MB po rozpakowaniu i około 50 MB spakowany. Około 24 MB z tego to środowisko uruchomieniowe .NET, które produkt zawiera. Sam OpenDevelop ma 922 MB.

| Aplikacja | Części | Rozpakowana | Spakowana |
|---|---|---|---|
| OpenWharf | `terminal`, `options`, `themes`, `editor`, `folders` | 191 MB | 49 MB |
| OpenDecompile | `decompiler`, `editor`, `options`, `themes` | 199 MB | 51 MB |
| OpenProbe | `options`, `themes` i Profiler | 180 MB | 48 MB |

To kompilacje dla macOS na Apple silicon z kompilacji Debug hosta. Większość oszczędności wynika z tego, co nigdy się nie wczytuje: .NET wczytuje zestaw dopiero wtedy, gdy kompilowana jest metoda, która go używa, więc host bez projektów nie potrzebuje Roslyn, MSBuild ani NuGet, o ile żadna ścieżka uruchamiania ich nie dotyka. Wewnątrz zestawów nic nie jest przycinane. Host znajduje typy według nazw z manifestów i XAML, więc konsolidator IL i Native AOT nie mają tu zastosowania.

## Czego nie zrobiono {#what-is-not-done}

- Windows i Linux. Skrypt pakujący jest dla nich napisany, ale nie był tam uruchamiany.
- Zestawu SDK dla produktów: typu projektu ze sprawdzeniami kompilacji, F5, pakowaniem i kontrolą zgodności. Dziś produkt pakuje się skryptem z repozytorium OpenDevelop.
- Części, które są tylko wymienione w standardzie.
- Żadne wydanie nie buduje produktu, a schemat nie jest zamrożony. Zostanie zamrożony po zbudowaniu na nim drugiego, innego produktu.

## Zobacz też {#see-also}

- [Jak działają rozszerzenia](concepts.md)
- [Samodzielne narzędzia](../tools/README.md): co robią te trzy produkty.
- Notatka projektowa [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) w repozytorium OpenDevelop, która jest tekstem rozstrzygającym.
