# Edytowanie kodu

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Czytaj i ulepszaj kod](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Uzupełnianie {#completion}

W plikach C# i Visual Basic oraz w innych językach z obsługą językową podczas pisania otwiera się lista sugestii. Pisz dalej, aby ją zawęzić, poruszaj się klawiszami strzałek i naciśnij Tab lub Enter, aby wstawić zaznaczoną pozycję.

![Lista sugestii po wpisaniu plants. w pliku C#](../../manual/images/completion.png)

- Ctrl+Space otwiera listę na żądanie.
- Ctrl+Shift+Space pokazuje parametry wywoływanej metody.

**Narzędzia > Opcje > Edytor tekstu > Uzupełnianie kodu** decyduje, kiedy otwiera się lista i które klawisze wstawiają pozycję.

Lista mówi też więcej, jak na obrazie:

- Obok nazwy widać jej parametry, a na końcu wiersza jej typ lub przestrzeń nazw. Wpisane litery są pogrubione, a przestarzała składowa jest przekreślona.
- Przyciski pod listą pokazują tylko niektóre rodzaje pozycji, takie jak metody lub typy. Najedź na przycisk, aby zobaczyć jego rodzaj.
- **Niezaimportowane** pokazuje lub ukrywa pozycje, których przestrzeni nazw Twój plik jeszcze nie używa. OpenDevelop pamięta ten wybór.
- Klawisz taki jak `.` lub `(` wstawia pozycję tylko tam, gdzie pozwala na to język. Tam, gdzie wpisujesz nową nazwę, na przykład parametr wyrażenia lambda, wstawiają ją tylko Tab i Enter.
- W językach z serwerem językowym Tab może zastąpić całe słowo przy kursorze, jeśli serwer to obsługuje.

Ile widać, zależy od języka. Obraz pochodzi z Windows. Przycisków i klawiszy jeszcze nie wypróbowałem.

## Wskazówki podczas czytania {#hints-while-you-read}

Edytor pokazuje więcej z tego, co wie język. Działa to w C# i w każdym języku, którego serwer językowy to oferuje.

![Kod C# ze śródwierszowymi podpowiedziami, podświetlonym symbolem i znacznikami zwijania na marginesie](../../manual/images/editor-language.png)

- **Śródwierszowe podpowiedzi** to małe szare teksty w wierszu. Podają parametr, do którego trafia wartość (`scale:`, `label:`), oraz typ, który zastępuje `var` (`: double`). Widać je na powyższym obrazie.
- **Podświetlane wystąpienia**: umieść kursor na symbolu, a jego inne użycia w pliku otrzymają tło.
- **Pomoc dotycząca parametrów** otwiera się po wpisaniu przecinka w wywołaniu, a bieżący parametr jest pogrubiony. Informacje o wydaniu mówią, że otwiera się też po `(` i klawiszami Ctrl+Shift+Space oraz że wymienia przeciążenia metody.

  ![Pomoc dotycząca parametrów dla Square.Area z drugim parametrem pogrubionym](../../manual/images/parameter-help.png)

- **Zwijanie** odpowiada strukturze kodu, zobacz [Zwijanie](#folding).

Śródwierszowe podpowiedzi można wyłączyć w **Narzędzia > Opcje > Edytor tekstu > Znaczniki i linijki** opcją **Pokazuj śródwierszowe podpowiedzi parametrów i typów**. **Podświetl symbole** na tej samej stronie wyłącza wystąpienia.

## Żarówka {#light-bulb}

Gdy OpenDevelop potrafi poprawić lub ulepszyć kod przy kursorze, pokazuje żarówkę. Kliknij ją, aby zobaczyć sugestie. Pochodzą z Roslyn i analizatorów Twojego projektu.

## Poruszanie się po kodzie {#moving-around}

| Przejście do | Polecenie | Skrót |
|---|---|---|
| Wiersza, typu lub pliku | **Szukaj > Przejdź do** | Ctrl+G |
| Definicji symbolu | **Szukaj > Przejdź do definicji** | F12 lub Ctrl+kliknięcie |
| Implementacji składowej interfejsu | **Szukaj > Przejdź do implementacji** | Ctrl+F12 |
| Typu zmiennej lub składowej | **Szukaj > Przejdź do definicji typu** | |
| Wszystkich użyć symbolu | **Szukaj > Znajdź odwołania** | Shift+F12 |
| Miejsc wywołujących metodę | **Szukaj > Znajdź wywołujących** | |
| Metod wywoływanych przez metodę | **Szukaj > Znajdź wywoływane funkcje** | |
| Typów pochodnych i przesłonięć | **Szukaj > Znajdź symbole pochodne** | F6 |
| Typów i składowych bazowych | **Szukaj > Znajdź symbole bazowe** | Alt+Home |
| Pasującego nawiasu | **Szukaj > Przejdź do pasującego nawiasu** | Ctrl+] |
| Następnej karty | **Okna > Następne okno** | Ctrl+Tab |

**Szukaj > Przejdź do** (Ctrl+G) po chwili od pisania wymienia też symbole rozwiązania, takie jak typy i metody. Wywołujący i wywoływane metody są pokazywane w panelu **Wyniki wyszukiwania**. Przejdź do implementacji i Przejdź do definicji typu przeskakują w odpowiednie miejsce. Nie wypróbowano, co robią, gdy miejsc jest kilka.

W dużym rozwiązaniu **Znajdź odwołania** może trwać minutę lub dłużej. Pasek stanu pokazuje, że działa, a przycisk **Anuluj** tam je kończy.

### Jak często coś jest używane {#openlens}

W C# i Visual Basic wiersz nad każdym typem i składową mówi, jak często są używane, na przykład „3 references”. To OpenLens. Kliknij go, aby zobaczyć listę miejsc. Licznik kończy się na „99+ references”, jak w Visual Studio. Lista nadal zawiera wszystkie, ale w dużym rozwiązaniu jej otwarcie może trwać minutę lub dłużej; pasek stanu pokazuje, że wyszukiwanie trwa.

Zakładka oznacza wiersz, do którego chcesz wrócić. Ctrl+K, Ctrl+K ustawia ją lub usuwa, a Ctrl+K, Ctrl+N i Ctrl+K, Ctrl+P przechodzą do następnej i poprzedniej. Panel **Zakładki** wymienia je wszystkie.

## Przeciąganie i upuszczanie {#drag-and-drop}

Możesz używać myszy między OpenDevelop a innymi programami:

- Upuść plik na edytor, aby go otworzyć.
- Przeciągnij zaznaczony tekst do innego programu lub tekst z innego programu do edytora. Escape anuluje przeciąganie.

Wypróbowano to w Windows, podobnie jak kopiowanie tekstu do Notatnika i z powrotem. Nie wypróbowałem tego w macOS i Linux.

## Wstawianie i zastępowanie {#insert-and-overwrite}

Pasek stanu pokazuje **INS**, gdy pisanie wstawia tekst, i **OVR**, gdy zastępuje tekst za kursorem. Klawisz Insert przełącza między nimi, jak w Visual Studio. Klawiatury Mac nie mają klawisza Insert. Tego jeszcze nie wypróbowałem.

## Znajdowanie i zamienianie {#find-and-replace}

**Szukaj > Znajdź** (Ctrl+Shift+F) i **Szukaj > Zamień** (Ctrl+H) przeszukują zaznaczenie, bieżący dokument, wszystkie otwarte dokumenty, projekt lub rozwiązanie. Przyjmują zwykły tekst, symbole wieloznaczne i wyrażenia regularne. **Znajdź wszystkie** wymienia każde dopasowanie w panelu **Wyniki wyszukiwania**. F3 przechodzi do następnego dopasowania.

## Zmiana nazwy {#rename}

Umieść kursor na symbolu i wybierz **Szukaj > Zmień nazwę** albo naciśnij Ctrl+R, Ctrl+R. Zmienia to symbol wszędzie w rozwiązaniu, w przeciwieństwie do znajdowania i zamieniania, które tylko porównuje tekst.

Od wersji OpenDevelop 6.0.2 nową nazwę wpisuje się w edytorze w polu nałożonym na starą. Pod polem są opcje **Zmień nazwy przeciążeń** (widoczna dla składowych, np. metod), **Uwzględnij komentarze** i **Uwzględnij ciągi znaków**; na początku są wyłączone. Naciśnij Enter, aby zmienić nazwę. Naciśnij Escape lub kliknij gdzie indziej, aby anulować. Jeśli nazwy nie można użyć, pole robi się czerwone, pokazuje powód i pozostaje otwarte. Wcześniejsze wersje pytają o nową nazwę w oknie dialogowym. Nazwy z platformy .NET lub z pakietu, takiej jak `Console`, nie można zmienić, o czym informuje pasek stanu.

## Formatowanie {#formatting}

Menu **Edycja > Format** wcina, przeformatowuje i komentuje kod, zmienia wielkość liter, sortuje wiersze i konwertuje między tabulatorami a spacjami. Menu kontekstowe edytora też ma polecenia komentowania, wcinania i przeformatowywania kodu.

**Przeformatuj** (Ctrl+K, Ctrl+D) działa też w plikach projektu i innych plikach XML. Formatuje zaznaczenie albo cały plik, jeśli nic nie zaznaczono. Zmienia tylko białe znaki między znacznikami. Plik, który nie jest poprawnie sformułowanym XML, pozostaje bez zmian, a panel Błędy mówi dlaczego. Wypróbowałem przypadek całego pliku z menu kontekstowego w pliku `.xml`, w systemie macOS z procesorem Apple silicon, ale nie zaznaczenie, plik projektu ani skrót.

Edytor może to robić przy zapisywaniu. W **Narzędzia > Opcje > Edytor tekstu > Zachowanie**, w sekcji **Zapisywanie**, wybierz **Formatuj dokument przy Zapisz i Zapisz wszystko**. Opcja obok usuwa i sortuje dyrektywy `using` przy zapisie. Obie są początkowo wyłączone. Wypróbowałem formatowanie z **Plik > Zapisz** na pliku C#; nie wypróbowałem opcji `using`.

### EditorConfig {#editorconfig}

Jeśli folder pliku lub folder nadrzędny ma plik `.editorconfig`, edytor bierze z niego następujące ustawienia:

- styl wcięć, rozmiar wcięcia i szerokość tabulatora;
- `insert_final_newline` i `trim_trailing_whitespace` przy zapisywaniu.

Ustawienie w pliku ma pierwszeństwo przed tym samym ustawieniem w **Narzędzia > Opcje**. Po zmianie pliku `.editorconfig` wybierz **Edycja > Format > EditorConfig: Załaduj ponownie**. **Edycja > Format > EditorConfig: Pokaż obowiązujące ustawienia** pokazuje, co dotyczy otwartego pliku.

## Duże pliki {#large-files}

Plik o ponad 3 000 000 znaków otwiera się z powiadomieniem **Duży plik**. Według powiadomienia kolorowanie składni, wyszukiwanie, edycja i uzupełnianie klawiszami Ctrl+Space nadal działają, a kolorowanie semantyczne, diagnostyka na żywo, OpenLens, śródwierszowe podpowiedzi, zwijanie i uzupełnianie podczas pisania są dla tego pliku wyłączone. Sprawdziłem tylko, że powiadomienie się pojawia i że plik ma kolorowanie składni.

## Duże rozwiązania {#large-solutions}

Po otwarciu rozwiązania z wieloma projektami błędy i liczniki odwołań pojawiają się po chwili, zwłaszcza na wolnym komputerze. Uzupełnianie na nie nie czeka: OpenDevelop przerywa liczenie, gdy tworzy listę. Programiści wypróbowali to z rozwiązaniem samego OpenDevelop w Ubuntu, na komputerze z czterema procesorami: lista uzupełniania pojawiała się po jednej do dwóch sekund, gdy liczenie trwało, a błędy pojawiały się i znikały w ciągu 20 sekund.

## Pisanie po chińsku, japońsku lub koreańsku {#typing-chinese-japanese-or-korean}

Tekst komponowany za pomocą metody wprowadzania w macOS lub Linux jest podkreślony, dopóki go nie zaakceptujesz. Jedno **Cofnij** usuwa wtedy cały tekst. Nie wypróbowałem tego.

## Niezapisane pliki {#unsaved-files}

OpenDevelop pyta o każdy zmieniony plik, gdy go zamykasz, także o taki, który nie należy do żadnego otwartego rozwiązania. Wypróbowałem to z dwoma plikami tekstowymi, przez automatyzację środowiska IDE w macOS: anulowanie pozostawiło środowisko IDE otwarte, a zapisanie zapisało oba pliki.

OpenDevelop kopiuje też niezapisany tekst co kilka sekund. Po awarii lub przerwie w zasilaniu przy następnym uruchomieniu proponuje jego przywrócenie. Od OpenDevelop 6.0.2 **Przywróć** otwiera też ponownie rozwiązanie lub folder, a potem wstawia tekst do jego plików.

## Zwijanie {#folding}

Kliknij znacznik po lewej stronie bloku, aby go zwinąć. Ctrl+M, Ctrl+M robi to samo dla bloku przy kursorze, a Ctrl+M, Ctrl+L dla wszystkich bloków. **Edycja > Zwijanie > Pokaż tylko definicje** zwija treści metod.

## Szablony kodu {#code-templates}

Szablon kodu to krótkie słowo zastępujące fragment kodu. Wpisz słowo i naciśnij Tab, aby wstawić kod. Szablony można zmieniać i dodawać własne w **Narzędzia > Opcje > Programowanie > Szablony kodu**.

## Opcje wyświetlania {#display-options}

**Narzędzia > Opcje > Edytor tekstu** zawiera strony edytora:

- **Ogólne**: numery wierszy, minimapa, zawijanie wierszy, zwijanie oraz liczniki odwołań nad typami i składowymi. Minimapa pokazuje cały plik przy prawej krawędzi, między tekstem a pionowym paskiem przewijania. Domyślnie jest wyłączona.
- **Znaczniki i linijki**: spacje, tabulatory, bieżący wiersz, linijka kolumn, podświetlane symbole i śródwierszowe podpowiedzi.
- **Zachowanie**: tabulatory, wcięcia i kółko myszy.

O czcionkach i kolorach zobacz [Czcionki, kolory i motywy](appearance.md).

## Co wypróbowano {#what-was-tried}

W testowej wersji 6.0.0 w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Sprawdzenia znajdują się w `tests/check-features.py`.

W projekcie konsolowym C#:

- trzy śródwierszowe podpowiedzi z powyższego obrazu, podświetlone użycia `area` oraz zwijanie dwóch klas i `Main`;
- pomoc dotycząca parametrów po wpisaniu przecinka (`double Square.Area(int scale, string label)`, z `string label` jako aktywnym parametrem) oraz po wpisaniu `(` w wywołaniu metody z dwoma przeciążeniami, gdzie wymieniono oba;
- symbol `Square` w **Przejdź do**;
- **Przejdź do implementacji** z `IShape.Area` do `Square.Area`, **Przejdź do definicji typu** ze zmiennej do jej klasy oraz **Znajdź wywołujących** (znaleziono jedno miejsce);
- **Znajdź wywoływane funkcje** na `Main`: znaleziono dwa miejsca, `Calc.Add` i konstruktor `Calc`; `Console.WriteLine` nie było na liście;
- minimapa była na początku wyłączona i pojawiła się po jej włączeniu.

W projekcie konsolowym Visual Basic: uzupełnianie po `name.` wymieniło 122 pozycje, w tym `Chars`; informacja po najechaniu na `name` mówiła `(local variable) name As String`; żarówka zaoferowała 7 akcji w wierszu, takich jak **Wyodrębnij metodę**; a błąd budowania `'Len' is not a member of 'String'` był też oznaczony w edytorze. W Visual Basic nie pojawiły się śródwierszowe podpowiedzi ani podświetlone użycia.

Z serwerem językowym HTML (`vscode-langservers-extracted`, zobacz [IntelliSense dla HTML](html-intellisense.md)): znaleziono łącza `other.html` i `x.png`, zwijanie działało, oba znaczniki elementu były podświetlone, informacja po najechaniu na `div` opisywała element, **Formatuj dokument** wcięło tabulatorami, a lista uzupełniania otworzyła się po wpisaniu `<`. Serwer nie zaoferował szybkich poprawek: środowisko IDE odpowiedziało, że nie obsługuje akcji kodu.

Nie wypróbowano: Ctrl+Shift+Space, wyłączania śródwierszowych podpowiedzi i podświetleń, innych serwerów językowych, Windows i Linux. Automatyzacja nie ma jak nacisnąć tego skrótu ani zmienić tych opcji, a ja nie przeklikałem okien ręcznie. Żarówka nie ma ramki.
