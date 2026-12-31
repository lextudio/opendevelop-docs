# OpenAvalon

[OpenAvalon](/pl/openavalon/) to dystrybucja WPF i Windows Forms z otwartym kodem źródłowym, utrzymywana przez LeXtudio. Przenosi znajomy model programowania na komputery, urządzenia mobilne i do przeglądarki. OpenDevelop używa OpenAvalon, a inne aplikacje mogą go używać bez OpenDevelop. Pakiety to wydania zapoznawcze, a zgodność zależy od aplikacji i platformy.

OpenAvalon łączy kod trzech projektów open source autorstwa Wiesława Šoltésa, LibreWPF, LibreWinForms i ProGPU, i dodaje nasze własne rozwiązania projektowe i poprawki. Jesteśmy wdzięczni za te projekty: przejmujemy ich nową pracę i oferujemy im z powrotem nasze zmiany. Pakiety nazywają się `OpenAvalon.*` i pasują do siebie, więc Twój program odwołuje się tylko do nich.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Uruchom program WPF lub Windows Forms w każdym systemie](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Jak rysowany jest tekst {#how-text-is-drawn}

Układ i pozycje glifów pochodzą z własnego silnika graficznego OpenAvalon, więc wiersze łamią się w tych samych miejscach w każdym trybie. Różnią się tylko piksele glifów. Mogą pochodzić z rasteryzatora systemu i wyglądają wtedy jak tekst innych programów w tym systemie, albo z własnego rasteryzatora OpenAvalon (ProGPU) i wtedy wyglądają tak samo w każdym systemie.

W Windows dotyczy to okien rysowanych przez własny mechanizm renderujący OpenAvalon, który jest trybem włączanym na życzenie. Zwykłe okna WPF używają tam mechanizmu renderującego WPF.

| System | Tryb | Do czego dobry | Ograniczenia | Jak go uzyskać |
|---|---|---|---|---|
| Windows | **ClearType**, przez DirectWrite: czerwony, zielony i niebieski są pokrywane osobno | Najostrzejszy tekst na zwykłych ekranach LCD przy 100% i to, co zwykle pokazują programy WPF | Wymaga nieprzezroczystego okna. Kolorowe krawędzie są widoczne po powiększeniu tekstu, także na zrzutach ekranu | Domyślny, jeśli ClearType jest włączony w Windows; `UseClearType` = `true` |
| Windows | **Skala szarości**, przez DirectWrite: jedno pokrycie na każdy piksel | Bez kolorowych krawędzi. Poprawny też w przezroczystych oknach i buforowanych warstwach. Wygląd WinUI | Nieco łagodniejszy niż ClearType przy 100% | Domyślny, jeśli ClearType jest wyłączony w Windows; `UseClearType` = `false` |
| macOS | **Core Text**, z wygładzaniem czcionek: jedno pokrycie na każdy piksel | Blisko natywnych programów Mac, z nieco grubszymi kreskami. Bez kolorowych krawędzi. Obsługuje czcionki zmienne | Wygląda inaczej niż ten sam program w innych systemach | `UseNativeGlyphRasterization` = `true` |
| Linux, 64-bitowy | **FreeType**, bez hintingu, kreski lekko pogrubione | Blisko innych programów Linux | Wymaga `libfreetype.so.6`. Czcionki zmienne rysuje OpenAvalon | `UseNativeGlyphRasterization` = `true` |
| Wszystkie | **Własny tryb OpenAvalon** | Ten sam wygląd w każdym systemie | Wygląda inaczej niż inne programy systemu | Domyślny w macOS i Linux; w Windows `UseNativeGlyphRasterization` = `false`. Jak dotąd jedyny tryb na iPadzie, Androidzie i w przeglądarce |

Który wybrać:

- **W Windows niczego nie ustawiaj** dla zwykłego programu na komputer. **Wybierz tam skalę szarości** dla przezroczystych okien lub gdy robisz zdjęcia swojego programu.
- **Włącz rasteryzator systemu** w macOS i Linux, gdy program ma wyglądać jak inne tam. OpenDevelop robi to w obu; w macOS wyłącza to opcja **Rysuj tekst w stylu macOS** w jego ustawieniach.
- **Wybierz własny tryb OpenAvalon**, gdy musi wyglądać tak samo wszędzie.

### Ustawianie trybu {#set-the-text-mode}

W pliku projektu:

```xml
<ItemGroup>
  <RuntimeHostConfigurationOption Include="ProGPU.Wpf.UseClearType" Value="false" />
</ItemGroup>
```

Albo w kodzie, za pomocą klasy `System.Windows.Media.ProGPU.ProGpuWpfTextRendering`:

```csharp
ProGpuWpfTextRendering.UseClearType = false;
```

`UseNativeGlyphRasterization` ustawia się w te same dwa sposoby. Zmiana jest widoczna przy następnym rysowaniu okna.

### Gdy przejmuje inny tryb {#when-another-mode-takes-over}

- Tam, gdzie ClearType nie może działać, tekst jest rysowany w skali szarości. `UseClearType` niczego nie zmienia poza Windows, a tekst, który tam prosi o ClearType, rysuje sam OpenAvalon.
- OpenAvalon rysuje glify, których nie rysuje rasteryzator systemu: obrócony tekst w Windows, a w macOS i Linux kolorowe glify oraz rozmiary poniżej 6 lub powyżej 48 pikseli fizycznych.
- `TextOptions.TextRenderingMode` na elemencie ma pierwszeństwo przed ustawieniami.
- Zmienna środowiskowa `PROGPU_FORCE_BUILTIN_GLYPH_RASTERIZER=1` wyłącza rasteryzator systemu w każdym systemie. Używaj jej do porównań.

W Windows programiści porównali tryby z DirectWrite, z czcionką Inter od 12 do 24 pikseli, w skali od 0 do 255: ClearType różni się najwyżej o 4, skala szarości najwyżej o 2, a własne rysowanie OpenAvalon średnio o 13 do 36.

Ta sekcja opisuje OpenAvalon 12.0.0-preview.242. Zbudowałem program z oboma ustawieniami w macOS, ale nie porównałem trybów w każdym systemie. Dostępność czcionek i metody wprowadzania różnią się w zależności od platformy. O ustawieniach tekstu OpenDevelop zobacz [Czcionki, kolory i motywy](/pl/manual/appearance#editor-font).

## WPF i Windows Forms w jednym programie {#wpf-and-windows-forms-in-one-program}

Program może używać obu platform interfejsu, a repozytorium ma taki przykład (`WpfWinFormsHello`). Dzielą część stosu pod sobą, ale jeszcze nie cały:

| Warstwa | Stan |
|---|---|
| Tekst i renderowanie | Wspólne: obie platformy rysują przez `OpenAvalon.Rendering` i `OpenAvalon.Text` (czcionki, kształtowanie, rasteryzacja glifów, tekst sformatowany) |
| Metoda wprowadzania i okna dialogowe plików | Wspólne: jedna kopia kodu obsługuje WPF i Windows Forms |
| WebView2 | Wspólne: kontrolki WPF i Windows Forms opierają się na tym samym rdzeniu WebView2 |
| Dostępność w macOS | Wspólne: jeden most do natywnych interfejsów API dostępności obsługuje obie |
| Zestawy środowiska uruchomieniowego | Wspólne: jedna kopia `System.Private.Windows.Core` i Accessibility |
| Schowek oraz przeciąganie i upuszczanie z innymi programami | Wspólne od 12.0.0-preview.225. W Windows WPF zachowuje własny kod schowka |
| Okna i wyskakujące okienka, monitory, okna dialogowe komunikatów, kolorów i czcionek | Jeszcze niewspólne: każda platforma ma własne |
| `WindowsFormsHost` (Windows Forms wewnątrz WPF) | Działa w macOS i Linux (arm64, Wayland i X11). W Windows hostowany formularz pokazuje się w oknie WPF; wprowadzania, fokusu i zmiany rozmiaru w nim nie sprawdzono |

Przeczytałem to z macierzy obsługi w repozytorium i nie uruchamiałem przykładów na potrzeby tej strony. „Tekst sformatowany jest wspólny” to założenie projektowe stosu tekstowego; nie sprawdzałem tego osobno.

## Używane codziennie przez duży program {#used-every-day-by-a-large-program}

OpenDevelop to duży program WPF: środowisko IDE z dokowaniem, edytorem kodu, projektantami, terminalem, debugerem i wieloma oknami narzędziowymi. Działa na OpenAvalon w Windows, macOS i Linux, a jego własne testy uruchamiają prawdziwe środowisko IDE i nim sterują: w ciągłej integracji działają w Windows i Linux, a w macOS na własnym komputerze Mac programisty. Problem z układem, wprowadzaniem, tekstem, wyskakującymi okienkami lub oknami ujawnia się więc najpierw w OpenDevelop i jest naprawiany w OpenAvalon. To więcej użycia, niż dostają własne przykłady platformy. Nie zastępuje to testowania Twojego programu na każdej platformie docelowej.

## Co zapewnia OpenAvalon {#what-openavalon-provides}

Oprócz uruchamiania programów WPF i Windows Forms na komputerze OpenAvalon zapewnia:

| Funkcja | Co daje | Stan |
|---|---|---|
| Generator źródeł XAML | Kompiluje XAML do kodu, z typowanymi ścieżkami powiązań, gdy podano typ danych | Uruchamiany w Windows, macOS, Linux, iOS i Android |
| C#, Visual Basic i F# jednakowo | SDK daje wszystkim trzem kod startowy. Generator źródeł XAML obsługuje Visual Basic tym samym generatorem, który zapisuje Visual Basic, a F# narzędziem MSBuild. Ścieżka F# nie ma wyrażeń C# ani hot reload | Przykłady dla F# oraz dla Visual Basic z generatorem i ze skompilowanym XAML (BAML) otwierają swoje okno w macOS, Windows i Linux (x64 i ARM64). Poprawność rysowania sprawdzono tylko w macOS |
| NativeAOT | Skompilowany XAML z natywnym publikowaniem dla obsługiwanych ścieżek aplikacji | Prototyp w macOS z procesorem Apple silicon; w iOS aplikację skompilowano z wyprzedzeniem i uruchomiono na symulatorze i jednym iPadzie; gdzie indziej planowane. Nie każda funkcja WPF działa z przycinaniem lub AOT |
| Urządzenia mobilne | Hosty iOS i Android uruchamiające wspólną aplikację | Uruchomienia odbyły się na symulatorze iOS i emulatorze Androida, więc telefony są w wersji zapoznawczej. Równomierności klatek na urządzeniu z Androidem ani podpisanej kompilacji dla sklepu nie wypróbowano |
| Przeglądarka | Host przeglądarkowy: ten sam widok WPF na kanwie WebGPU w WebAssembly, na .NET 11, z Mono AOT przy publikowaniu. Wprowadzanie, schowek, dotyk, kursor myszy i metody wprowadzania (przez TextCore) są przekazywane ze strony | Wersja zapoznawcza. Host nie ma dostępności, widoku WWW, drukowania, okien dialogowych plików ani Windows Forms. Wypróbowany w Chromium i Safari w macOS oraz w Safari na iPhonie (pierwsza klatka po około 12 sekundach z Mono AOT i Brotli). Wymaga pakietu roboczego `wasm-tools` i przeglądarki z WebGPU i WebAssembly exnref (Chrome 137 lub nowszy). Nie wypróbowano: Firefox, prawdziwego telefonu z Androidem i komputera Linux z GPU. Przeglądarka nie ma czcionek systemowych, więc aplikacja dla języka chińskiego, japońskiego lub koreańskiego dostarcza własną czcionkę |
| Zawartość internetowa | Kontrolka `WebBrowser` z widokiem WWW systemu | Działa w macOS, iOS i Android; nie w Linux. Nie ma `Document`, a jej strona leży nad wszystkim innym, co WPF rysuje w oknie |
| WebView2 | API WebView2 w przestrzeniach nazw Microsoftu, jako `OpenAvalon.Web.WebView2.*` (Core, WPF, Windows Forms) nad widokiem WWW systemu. To podzbiór API Microsoftu (37 ze 127 typów rdzenia), więc kod kompiluje się bez zmian tylko wtedy, gdy używa tego podzbioru. `WebBrowser` dla WPF i Windows Forms działa na nim | Od preview.199: macOS, symulator iOS, emulator Androida i Windows (x64 i ARM64), z plikami cookie, obiektami hosta, uprawnieniami, pobieraniem i nowymi oknami. W Windows przykład WPF przeszedł 40 z 42 sprawdzeń; dwa nieudane dotyczą pobierania, które jest dołączone, ale nie w pełni sprawdzone. Kontrolki Windows Forms nie wypróbowano w Windows. Nie ma zaplecza dla Linux ani przeglądarki |
| Schowek oraz przeciąganie i upuszczanie | Tekst, HTML, RTF, obrazy, pliki i własne formaty wymieniane z innymi programami, dla WPF i Windows Forms | Od 12.0.0-preview.225, w Windows, macOS i Linux. Przeciąganie z innych programów i do nich nie działa na telefonach i w przeglądarce. [Uwagi OpenAvalon](https://github.com/lextudio/openavalon/blob/main/doc/clipboard.md) wymieniają ograniczenia. Wypróbowano w Windows, z programem WPF i programem Windows Forms: wklejanie obrazu z Narzędzia Wycinanie i upuszczanie pliku z Eksploratora plików. Pozostałych formatów, przeciągania z programu, macOS i Linux nie wypróbowano |
| Drukowanie w WPF | CUPS w macOS i Linux, systemowy ekran drukowania w iOS i Android | Uruchamiane w tych systemach. Windows Forms drukuje tylko w Windows |
| Dostępność | Mosty platform od elementów równorzędnych automatyzacji WPF do natywnych interfejsów API dostępności | Częściowa w Windows, macOS, iOS i Android, brak w Linux i w przeglądarce. Żaden czytnik ekranu jeszcze jej nie zakwalifikował. Testuj z technologią wspomagającą, którą obsługujesz |
| `WindowsFormsHost` | Hostowanie Windows Forms wewnątrz WPF | Działa w macOS i Linux (arm64). W Windows hostowany formularz się pokazuje; wprowadzania, fokusu i zmiany rozmiaru nie sprawdzono |

Aktualne przykłady i ich przetestowane konfiguracje znajdziesz w [repozytorium OpenAvalon](https://github.com/lextudio/openavalon/tree/main/samples).

## Pobieranie pakietów {#get-the-packages}

[Używanie pakietów OpenAvalon](use-openavalon.md) wyjaśnia źródło pakietów, wersję SDK i generator źródeł XAML.

## Zgłaszanie problemu {#report-a-problem}

Otwórz zgłoszenie w [OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). Podaj wersję pakietu, system operacyjny i architekturę oraz mały program, który odtwarza problem.
