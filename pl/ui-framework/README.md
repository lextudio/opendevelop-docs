# Platforma interfejsu użytkownika

OpenAvalon przenosi znajomy model programowania WPF na komputery, urządzenia mobilne i do przeglądarki. Sam OpenDevelop używa OpenAvalon, aby uruchamiać swoje środowisko IDE oparte na WPF w Windows, macOS i Linux. Pakiety OpenAvalon to wydania zapoznawcze; przetestuj aplikację na każdej platformie docelowej, zanim zaplanujesz wydanie.

[Poznaj OpenAvalon](/pl/openavalon/), aby zobaczyć, co zapewnia na każdej platformie.

## Zacznij tutaj {#start-here}

1. [Twój pierwszy program OpenAvalon](first-program.md): utwórz mały program i uruchom go w swoim systemie.
2. [Migrowanie programu WPF lub Windows Forms](migrating.md): zmień istniejący projekt krok po kroku.
3. [OpenAvalon](openavalon.md): co zapewnia, w tym kompilację XAML, hosty mobilne i przeglądarkowe, dostępność i drukowanie.
4. [Używanie pakietów OpenAvalon](use-openavalon.md): dodaj źródło pakietów i włącz generator źródeł XAML.

## Z czego się składa {#what-it-is-made-of}

OpenAvalon uruchamia programy WPF i Windows Forms w Windows, macOS i Linux oraz programy WPF w iOS, Android i w przeglądarce, w WebAssembly. Program może używać WPF, Windows Forms lub obu. Silnik graficzny pod nimi rysuje za pomocą Metal, Vulkan lub Direct3D 12, a w przeglądarce za pomocą WebGPU. Zwykle nie wybierasz części samodzielnie: dostarcza je `OpenAvalon.Sdk`.

OpenAvalon utrzymuje LeXtudio, tak jak OpenDevelop. Jego własny kod jest objęty [licencją MIT](https://github.com/lextudio/openavalon/blob/main/LICENSE); [informacje o składnikach innych firm](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) wymieniają zawarte projekty i ich licencje.

## Skąd pochodzi {#where-it-comes-from}

OpenAvalon łączy kod trzech projektów open source autorstwa Wiesława Šoltésa: LibreWPF, LibreWinForms i ProGPU. Są na licencji MIT i jesteśmy za nie wdzięczni. LeXtudio dodaje własne rozwiązania projektowe i poprawki, przejmuje nową pracę z tych projektów, oferuje im z powrotem swoje zmiany i publikuje pakiety pasujące do siebie.

## W porównaniu z WPF i Windows Forms firmy Microsoft {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| Systemy | Windows | Windows, macOS i Linux |
| Stan | Produkt ze wsparciem | Wersja zapoznawcza |
| Część zestawu .NET SDK | Tak | Nie, plik projektu wskazuje pakiet `OpenAvalon.Sdk` |
| Drukowanie i dostępność | Tak | Różnią się w zależności od dystrybucji i platformy; zobacz [OpenAvalon](openavalon.md) |

OpenDevelop działa z obiema. W nowym projekcie rozważ rozpoczęcie od `OpenAvalon.Sdk`, także gdy program jest przede wszystkim dla Windows: najlepiej współpracuje z OpenDevelop. Szablony projektów są dołączone, widok projektu działa w Windows, macOS i Linux, a program można później uruchomić w innych systemach. Jak zacząć, pokazuje [Twój pierwszy program OpenAvalon](first-program.md).

Wybierz wersję Microsoftu, jeśli potrzebujesz produktu ze wsparciem, a nie wersji zapoznawczej. Widok projektu dla projektu, który jej używa, jest dostępny tylko w Windows.

## Uzyskiwanie pomocy {#getting-help}

Pytania, pomysły i zgłoszenia błędów są mile widziane jako [zgłoszenia GitHub w OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), niezależnie od tego, czy dotyczą środowiska IDE, czy OpenAvalon. Podaj wersję pakietu, system operacyjny i architekturę oraz mały program, który odtwarza problem.
