# Projektanci wizualni

Projektant pokazuje okno lub formularz tak, jak wygląda, obok jego kodu. OpenDevelop ma jednego dla plików XAML programów WPF i jednego dla Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twój pierwszy program WPF](walkthroughs/first-wpf-program.md), [Pokaż dane w oknie WPF](walkthroughs/wpf-data-and-styles.md), [Twój pierwszy program Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Widok projektu {#the-design-view}

Gdy otworzysz plik `.xaml` lub główny plik formularza, edytor pokazuje dwie części: u góry projekt, a poniżej kod. Karty pod projektem przełączają między tymi widokami. Wiersz nad kartami mówi, który projektant narysował obraz, na przykład „Rendered by OpenAvalon design host”.

![Widok projektu okna z kodem XAML poniżej](../../manual/images/designer.png)

Pasek narzędzi nad projektem ma powiększenie obrazu. Wybierz **Właściwości** w menu **Widok**, aby zobaczyć właściwości zaznaczonego elementu. **Widok > Konspekt** pokazuje elementy w postaci drzewa.

### Więcej miejsca dla jednej części {#split-bar}

Pasek z kartami leży między projektem a kodem. Przeciągnij go, aby powiększyć jedną z dwóch części. Jego przyciski zamieniają części miejscami, przenoszą drugą do osobnego okna, ustawiają je obok siebie lub jedną nad drugą i zwijają drugą. Tego jeszcze nie wypróbowałem.

### Pisanie XAML obok projektu {#live-design}

Projekt okna WPF podąża za kodem XAML wpisywanym poniżej, mniej więcej pół sekundy po ostatnim klawiszu. Zmiana w projekcie pojawia się w XAML od razu. Otwarty projekt pokazuje też zmienione kontrolki po zbudowaniu.

Dopóki XAML zawiera błąd, pozostaje ostatni kompletny projekt, a wiersz stanu mówi, co jest nie tak. Nie można niczego zmieniać w projekcie, dopóki XAML nie będzie znowu poprawny. Plik zachowuje to, co wpisano.

Tego jeszcze nie wypróbowałem.

::: warning Zaktualizuj z 6.0.0
W 6.0.0 tekst wpisany po kliknięciu karty **Projekt** może nie trafić do zapisanego pliku. Wersja 6.0.1 to naprawia. Zobacz [Aktualizacje](installation.md#updates).
:::

## Programy WPF {#wpf-programs}

W systemie Windows program używający Microsoft WPF rysuje własny host projektowy Microsoftu. W systemach macOS i Linux takiego hosta nie ma, więc widok projektu informuje, że projekt używa Microsoft WPF, który działa tylko w Windows. Program używający OpenAvalon jest rysowany w każdym systemie. Zobacz [Migracja programu WPF lub Windows Forms](../ui-framework/migrating.md) i [Twój pierwszy program OpenAvalon](../ui-framework/first-program.md).

## Programy Windows Forms {#windows-forms-programs}

Formularz rysuje host projektowy OpenAvalon. Karty to **Projekt** i **Kod źródłowy**. W przypadku formularza utworzonego dla Windows Forms firmy Microsoft zobacz [Migracja programu WPF lub Windows Forms](../ui-framework/migrating.md#windows-forms).

## Edytowanie okna lub formularza {#edit-a-window-or-a-form}

OpenDevelop sam jest programem OpenAvalon, a OpenAvalon to projektant działający w każdym systemie. Te kroki wypróbowano z oknem OpenAvalon; dalej opisano różnice dla Windows Forms. Projektantów Microsoft WPF i Microsoft Windows Forms, istniejących tylko w Windows, nie wypróbowano.

1. Pokaż panel **Przybornik**. Wymienia on kontrolki, które można dodać, w grupach z Visual Studio: **Typowe kontrolki WPF** i **Wszystkie kontrolki WPF** dla okna WPF. Kontrolki z Twojego projektu i jego odwołań są na początku. Przewijaj listę lub pisz w polu u góry, aby ją zawęzić.
2. Przeciągnij kontrolkę z panelu na projekt. Projektant dodaje element do XAML i go zaznacza. Są też [inne sposoby](#place-a-control).
3. Kliknij element w projekcie, aby go zaznaczyć, albo wybierz go w **Widok > Konspekt**. Panel **Właściwości** pokazuje jego właściwości. Zmień jedną, na przykład `Content` przycisku, a XAML zmieni się razem z nią. Kliknięcie paska tytułu narysowanego okna zaznacza samo okno, a kliknięcie obok projektu nie zaznacza nic.
4. Naciśnij przycisk z błyskawicą w panelu Właściwości, aby wyświetlić zdarzenia elementu. Kliknij dwukrotnie nazwę `Click`, a projektant doda `Click="Button_Click"` do XAML i pustą metodę `Button_Click` do `MainWindow.xaml.cs`, po czym otworzy tę metodę. Aby [samodzielnie wybrać nazwę](#event-names), wpisz ją obok zdarzenia i naciśnij Enter.
5. Zapisz plik. Zmiany są w plikach źródłowych, więc można je przeczytać na karcie **XAML**.

Od OpenDevelop 6.0.2 niezakotwiczony bok zaznaczonego elementu pokazuje na szaro odległość do krawędzi kontenera lub komórki Grid.

![Panel Przybornik obok okna OpenAvalon](../../manual/images/designer-tools.png)

Nowa kontrolka ma rozmiar odpowiedni do swojego typu: przycisk ma 75 szerokości i 23 wysokości, ustawione w XAML. Etykieta lub pole wyboru nie ma tam rozmiaru i jest tak duża jak jej tekst. Wypróbowałem to w testowej wersji 6.0.0 w systemie macOS, także z polem tekstowym i listą, przez automatyzację środowiska IDE.

<a id="place-a-control"></a>**Inne sposoby dodawania kontrolki.** Zaznacz kontrolkę w panelu Przybornik, a potem kliknij w projekcie, aby umieścić ją w zwykłym rozmiarze, lub narysuj myszą jej prostokąt. Esc rezygnuje z wyboru. Dwukrotne kliknięcie lub Enter w panelu Przybornik dodaje ją do zaznaczonego kontenera. Wszystko to działa też dla formularza. Jeszcze tego nie wypróbowałem.

**Łatwiejsze wartości w panelu Właściwości.** Dotyczy to okien WPF. Wypróbowałem to na testowej wersji 6.0.0 w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` i właściwości, które mogą też być puste, takie jak `IsChecked` pola wyboru, mają listę rozwijaną ze znanymi wartościami. Nadal można wpisać wartość, na przykład `450` jako grubość. Właściwości `TextDecorations` wcześniej nie można było edytować.
- `FontFamily` wymienia zainstalowane czcionki, każdą zapisaną jej własnymi literami. Pozycje `TextDecorations` pokazują swoje linie.
- `RowDefinitions` i `ColumnDefinitions` elementu `Grid` pokazują rozmiary jako tekst, taki jak `40, *, Auto`, i można w nim pisać. Przycisk obok otwiera po jednym wierszu dla każdego wiersza lub kolumny, z numerem, jednostką i obecnym rozmiarem oraz przyciskami wstawiania i usuwania. Po wstawieniu lub usunięciu wiersza lub kolumny kontrolki w pozostałych zostają tam, gdzie były. Jedno **Cofnij** cofa jedną zmianę. Gdy rozmiar jest powiązany z danymi albo wszystkie rozmiary są zapisane w jednym atrybucie, takim jak `RowDefinitions="40,*"`, można je zmieniać tylko w XAML. Nie wypróbowałem tych dwóch przypadków. Ten edytor sprawdzono tylko w macOS.

**Menu Edycja.** **Wytnij**, **Kopiuj**, **Wklej**, **Usuń**, **Cofnij** i **Ponów** działają także w projekcie, z menu i za pomocą skrótów klawiszowych. Od wersji 6.0.1 działają one również od razu po kliknięciu karty **Projekt** oraz z panelu **Konspekt**. Shift+kliknięcie lub Ctrl+kliknięcie dodaje element do zaznaczenia albo go z niego usuwa.

### Samodzielne nazywanie procedury obsługi zdarzenia {#event-names}

Nazwa wpisana obok zdarzenia w panelu Właściwości także otrzymuje swoją metodę.

- Naciśnij Enter, a projektant doda metodę. Pozostajesz w panelu. Jeśli klasa ma już metodę o tej nazwie, projektant użyje jej.
- Nazwa, której metoda nie może mieć, na przykład `class`, jest odrzucana, a panel znów pokazuje starą nazwę.
- Wyczyść nazwę, aby usunąć procedurę obsługi z elementu. Metoda zostaje w Twoim kodzie.
- Strzałka obok nazwy wymienia metody pasujące do zdarzenia. Wybierz jedną, aby jej użyć. Działa to w C# i Visual Basic, ale nie w F#. F4 otwiera listę z klawiatury.

W oknie WPF jedno **Cofnij** cofa razem nazwę i nową metodę. Wypróbowałem to w oknach C#, Visual Basic i [F#](vb-fsharp-desktop.md#events-in-an-f-window) oraz w formularzu C#. W C# wypróbowałem też nazwę już istniejącej metody oraz listę w oknie i w formularzu.

### Przenoszenie i zmiana rozmiaru na rastrze {#raster}

Element okna WPF, który przenosisz lub którego rozmiar zmieniasz, przyciąga się do rastra o skoku 8, a raster widać w projekcie, dopóki nie puścisz. Jeśli w starszej wersji wybrano coś innego, Twój wybór pozostaje.

Pasek narzędzi nad projektem ma przycisk wyłączający przyciąganie, listę z innymi szerokościami i przycisk ukrywający raster podczas przeciągania. Inny przycisk włącza i wyłącza prowadnice do innych elementów.

Formularz początkowo przyciąga się do linii przy innych kontrolkach i nie pokazuje wtedy rastra. Aby użyć rastra, wybierz **Przyciągaj do siatki** dla **Tryb wyrównywania** w opcjach siatki w **Narzędzia > Opcje > Projektant formularzy Windows**. Nie wypróbowałem tego ustawienia.

Wypróbowałem przenoszenie i zmianę rozmiaru przycisku w oknie WPF oraz zmianę rozmiaru przycisku w formularzu przy pierwszych ustawieniach.

### Ustawianie czcionki w jednym miejscu {#font-area}

Panel Właściwości ma rodzinę, rozmiar i style czcionki zaznaczonego elementu razem w jednym miejscu. W przypadku elementu WPF są w kategorii **Tekst**, a kontrolki Windows Forms w kategorii **Wygląd**.

- Wybierz rodzinę z listy lub wpisz jej nazwę.
- Wybierz lub wpisz rozmiar. Sama liczba oznacza w WPF piksele. W kontrolce Windows Forms zachowuje jednostkę, którą ma czcionka, początkowo punkty. Można też wpisać jednostkę, na przykład `18pt` lub `20px`. Okna WPF przechowują piksele, więc `18pt` staje się `24`.
- Przyciski włączają i wyłączają pogrubienie, kursywę i podkreślenie. Kontrolka Windows Forms ma też przycisk przekreślenia.

Tekst, który nie jest rozmiarem, niczego nie zmienia. Jedno **Cofnij** cofa jedną zmianę. Pojedyncze właściwości, takie jak `FontWeight`, można nadal pokazać dla wartości, których przyciski nie mają. Podczas wyszukiwania w panelu lub sortowania go według nazwy widać tylko pojedyncze właściwości.

Wypróbowałem to z blokiem tekstu, przyciskiem i etykietą, w projektach WPF i Windows Forms z OpenAvalon, z testową wersją 6.0.0 w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Programiści OpenDevelop wypróbowali to w Windows. Nie wypróbowałem listy rodzin ani kilku zaznaczonych jednocześnie elementów.

### Ustawianie rozmiaru, położenia i marginesów w jednym miejscu {#layout-area}

Pierwsze wiersze kategorii **Układ** ustawiają układ zaznaczonego elementu, dla elementów WPF i kontrolek Windows Forms.

| Wiersz | WPF | Windows Forms |
|---|---|---|
| Rozmiar | Osobne pole na szerokość i na wysokość. Puste pole oznacza `Auto` | Jedno pole z szerokością i wysokością |
| Położenie | | `Location`, jedno pole z X i Y |
| Wyrównanie | Po cztery przyciski dla `HorizontalAlignment` i `VerticalAlignment`. Kliknij aktywny, aby wrócić do wartości domyślnej | |
| `Margin`, `Padding` | Jedno pole z całą wartością: lewo, góra, prawo, dół | Tak samo |

- Naciśnij Enter lub opuść wiersz, aby ustawić wartość. Esc przywraca starą. Liczby w wierszu są ustawiane razem.
- Aby ustawić wszystkie cztery strony naraz, wpisz je w polu, na przykład `8,4` dla lewej i prawej, a potem góry i dołu.
- Przycisk obok wartości z kilkoma liczbami rozwija osobne pole dla każdej strony. Tego nie wypróbowałem.
- Windows Forms przyjmuje tu tylko liczby całkowite. To, co nie jest liczbą, niczego nie zmienia.
- Znacznik na końcu wiersza pokazuje, że wartość ustawia sam element. Kliknij go, aby wrócić do wartości domyślnej.
- Przycisk **...** w pierwszym wierszu pokazuje także pojedyncze właściwości.

Pola szerokości, wysokości lub rozmiaru czcionki w oknie WPF mają strzałki i przyjmują słowo lub jednostkę, na przykład `Auto` lub `2in`. Błędna wartość dostaje czerwoną ramkę z przyczyną już podczas pisania. Tego jeszcze nie wypróbowałem.

`BorderThickness` i `CornerRadius` w oknie WPF mają takie samo pole we własnych wierszach. Rogi idą zgodnie z ruchem wskazówek zegara od lewego górnego. Wartość, która nie jest czterema liczbami, na przykład powiązanie, jest pokazywana jako tekst.

### Wybieranie kolorów i pędzli {#brush-area}

Kliknij kolor właściwości takiej jak `Background` lub `BackColor` w panelu Właściwości. Poniżej wiersza otworzy się edytor, a każda zmiana od razu pojawia się w projekcie. Kliknij kolor ponownie lub krzyżyk, aby go zamknąć.

Dla elementu WPF edytor ma następujące karty:

- **Brak pędzla** usuwa pędzel.
- **Jednolity kolor** ma pole do wybierania i pola na liczby koloru.
- **Gradient** ma pasek z kolorami gradientu i mały wskaźnik pod paskiem dla każdego koloru. Kliknij pasek, aby dodać kolor. Przeciągnij jego wskaźnik, aby go przenieść, albo przeciągnij wskaźnik w dół i puść, aby usunąć kolor. Nad paskiem wybierz **Liniowy** lub **Promienisty**. Przyciski obok odwracają gradient lub przechodzą do poprzedniego lub następnego koloru.
- **Obraz** wypełnia właściwość obrazem.
- **Zasoby** ma pędzle z zasobów okna i kolory systemowe.

Kontrolka Windows Forms ma tylko **Jednolity kolor** i **Zasoby**. Ta druga karta wymienia kolory z nazwami, takimi jak `Highlight`.

W polu Esc cofa to, co wpisano, a po naciśnięciu Enter pozostajesz w polu.

Podczas wyszukiwania w panelu edytor nadal otwiera się poniżej wiersza. Gdy panel jest posortowany według nazwy, otwiera się w osobnym oknie. W obu przypadkach wiersze układu są znowu pojedynczymi właściwościami.

Jedno **Cofnij** cofa jedną zmianę w obu edytorach. Wypróbowałem wiersze układu, wcześniejszy projekt pól dla czterech stron, jednolity kolor i gradient z przyciskiem i obramowaniem w WPF oraz wiersze układu i kolor z przyciskiem w Windows Forms. Było to w projektach z OpenAvalon, z testową wersją 6.0.0 w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Nie wypróbowałem obrazu, przeciągania na pasku gradientu ani kilku zaznaczonych jednocześnie elementów.

### Pokazywanie przykładowych wartości w oknie WPF {#design-data}

Tekst pochodzący z powiązania danych jest w projekcie pusty, ponieważ program nie działa. Projektant pokazuje wartości zapisane z przedrostkiem `d:`. Program je ignoruje.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` z `d:DesignInstance` daje powiązaniom obiekt. Z `IsDesignTimeCreatable=True` projektant tworzy obiekt `Person` i pokazuje jego wartości. Bez tego powiązane teksty pozostają puste.
- `d:` przed inną właściwością, na przykład `d:Text`, ustawia jej wartość tylko w projekcie.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` wypełnia listę zmyślonymi elementami. Pasują one do powiązań szablonu elementu lub kolumn.
- Element taki jak `<d:Button>` istnieje tylko w projekcie.

`ListBox`, `ListView` lub `DataGrid` przeciągnięte z panelu Przybornik od razu dostają przykładowe dane. Aby to wyłączyć, wyczyść opcję **Pokazuj przykładowe dane na nowych listach** w **Narzędzia > Opcje > Edytor tekstu > Edytor WPF**.

### Zmienianie typowych właściwości przy elemencie {#suggested-actions}

Zaznaczony element w oknie WPF ma obok żarówkę. Kliknij ją albo naciśnij Ctrl+. (klawisz kropki).

- **Właściwości wspólne** zawiera właściwości zmieniane najczęściej, takie jak `Text`, `FontSize` i `Margin`. W przypadku listy `ShowSampleData` włącza i wyłącza przykładowe dane.
- **Powiązanie** wiąże właściwość z danymi. Wybierz właściwość, wpisz ścieżkę, na przykład `Name`, i wybierz **Powiąż**. **Usuń** usuwa powiązanie.

Wypróbowałem przykładowe wartości i żarówkę w oknie OpenAvalon, w kompilacji rozwojowej w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE, a nie myszą ani klawiaturą.

### Przenoszenie wartości do zasobu {#convert-to-resource}

Wartość elementu można zamienić w zasób strony, a potem używać go także dla innych elementów.

1. Zaznacz element, na przykład przycisk z czerwonym `Background`.
2. W panelu Właściwości kliknij prawym przyciskiem myszy nazwę właściwości i wybierz **Konwertuj na nowy zasób...**.
3. Wpisz nazwę, na przykład `Accent`.

Projektant przenosi wartość do zasobów okna i odwołuje się do niej:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Polecenie pojawia się tylko wtedy, gdy właściwość ustawia sam element, i nie dla powiązania ani wartości, która już jest zasobem. Nazwa musi być nowa. Zasób trafia do edytowanego pliku, a nie do `App.xaml`.

### Zmienianie szablonu kontrolki {#copy-template}

Szablon określa, jak rysowana jest kontrolka. Możesz zacząć od tego, który kontrolka ma teraz: kliknij ją prawym przyciskiem myszy w projekcie i wybierz **Edytuj szablon > Edytuj kopię**. Projektant zapisuje szablon w zasobach okna wraz z używanymi przez niego pędzlami i stylami i ustawia `Template` kontrolki. Następnie zmieniaj go w XAML.

Dodaje to wiele wierszy: przycisk dostaje dziewięć pędzli i jeden szablon. Nazwy mają numer, na przykład `ButtonTemplate1`. Projektant odrzuca szablony pochodzące z `App.xaml`, z innego pliku zasobów lub z biblioteki kontrolek.

Jedno **Cofnij** cofa każde z tych poleceń. Wypróbowałem oba w oknie OpenAvalon, z testową wersją 6.0.0 w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Szablony dotyczyły przycisku, pola wyboru, edytowalnego pola kombi i suwaka, a program nadal się budował. Nie wypróbowałem Microsoft WPF ani przypadków, w których projektant odrzuca szablon.

### Windows Forms {#windows-forms}

Kroki są takie same dla formularza. Dla formularza panel Przybornik ma grupy, które Visual Studio ma dla Windows Forms, takie jak **Typowe kontrolki** i **Kontenery**. Gdy upuścisz kontrolkę z innego projektu rozwiązania, projektant dodaje odwołanie do projektu. Tego nie wypróbowałem. Upuszczony przycisk staje się polem `button1` i kodem, który je tworzy. Zmieniony `Text` staje się wierszem `button1.Text = "Clear";`, a zdarzenie wierszem takim jak `button1.Click += ClearClicked;`. Te wiersze są w pliku `.Designer.cs` formularza. W Visual Basic metoda otrzymuje zamiast takiego wiersza `Handles Button1.Click`; tego też nie wypróbowałem. Zmiana dotyka tylko własnych instrukcji w `InitializeComponent`, a są one w kolejności, w jakiej zapisuje je Visual Studio. Nie porównałem wyniku z Visual Studio.

`Font` w panelu Właściwości rozwija listę zainstalowanych czcionek, rozmiar i style, które są [zawsze widoczne](#font-area). Gdy formularz podaje czcionkę, której nie ma na Twoim komputerze, projektant zachowuje tę nazwę. Tego nie wypróbowałem.

Można edytować właściwości, które `ToolTip` lub `ErrorProvider` przekazują innym kontrolkom. Zaznacz kontrolkę, a panel Właściwości pokaże je z nazwą składnika, na przykład **ToolTip on toolTip1**. Pusty tekst usuwa etykietkę narzędzia. Wypróbowałem to dla przycisku w projekcie C#, w kompilacji rozwojowej w systemie macOS z procesorem Apple silicon, przez automatyzację środowiska IDE. Programiści OpenDevelop mówią, że działa to także w projektach Visual Basic.

**Obrazy i teksty projektu.** Projektant pokazuje obraz, tekst lub ustawienie, które formularz bierze z zasobów lub ustawień projektu, na przykład `Properties.Resources.logo`. Nie trzeba najpierw budować projektu. Aby wybrać obraz, zaznacz kontrolkę taką jak `PictureBox` i kliknij **...** obok `Image` w panelu Właściwości. Menu wymienia obrazy z zasobów projektu. **Z pliku...** umieszcza inny obraz w zasobach formularza, a **(brak)** usuwa obraz. Jeśli projekt nie ma obrazów, przycisk od razu otwiera okno wyboru pliku. Wypróbowałem obraz i tekst w projekcie C#, w testowej wersji 6.0.0 w systemie macOS, przez automatyzację środowiska IDE. Nie wypróbowałem ustawień, **Z pliku...** ani Visual Basic.

![Formularz z zaznaczonym nowym przyciskiem i jego właściwościami](../../manual/images/designer-properties.png)

**Przenoszenie, kopiowanie i wklejanie.**

- Upuść kontrolkę w dowolnym kontenerze, na przykład w komórce `TableLayoutPanel` lub panelu `SplitContainer`, albo przeciągnij ją z jednego kontenera do drugiego. Projektant zaznacza miejsce pod myszą.
- Wklejona kontrolka zachowuje swój rozmiar, a skopiowany kontener zachowuje swoją zawartość. Można też wklejać do innego formularza.
- **Wklej** umieszcza kopię w zaznaczonym kontenerze.

**Ustawienia, formaty i maski.** Wiersz **(ApplicationSettings)** w panelu Właściwości wiąże właściwość z ustawieniem projektu. Wiersze `FormatString` listy i `Mask` kontrolki `MaskedTextBox` mają przycisk otwierający okno dialogowe ze zwykłymi możliwościami wyboru.

**Kod zmieniony ręcznie.** Projektant może zmienić lub usunąć z `InitializeComponent` kod, którego żaden projektant nie pisze, taki jak `#if` lub pętla. Jego pasek stanu wymienia pierwszy taki wiersz. Własny kod trzymaj w konstruktorze po wywołaniu `InitializeComponent` albo w innej metodzie.

Wypróbowałem to w testowej wersji 6.0.0 w systemie macOS z formularzem C#, przez automatyzację środowiska IDE: przycisk w `Panel` i pole wyboru w `FlowLayoutPanel`, panel skopiowany wraz z przyciskiem do innego kontenera, dwa okna dialogowe i ostrzeżenie dla `#if`. Nie wypróbowałem przeciągania myszą, pozostałych kontenerów, wklejania do innego formularza ani **(ApplicationSettings)**.

**Zmiany z zewnątrz.** Od wersji 6.0.1, gdy inny program zmieni formularz, projekt od razu pokazuje tę zmianę. Dopóki w kodzie jest błąd składni, pozostaje ostatni obraz, przygaszony, a pasek stanu podaje nazwę pliku i wiersz. Projekt wraca, gdy kod jest poprawny.

### Formularze utworzone dla .NET Framework {#net-framework-forms}

.NET używa większej domyślnej czcionki niż .NET Framework. Program pokazuje więc starszy formularz większy, niż mówi jego kod, i projektant też pokazuje go w tym rozmiarze. Widać to w kodzie: `AutoScaleDimensions` to `6, 13` zamiast `7, 15`.

- Otwarcie formularza nie zmienia pliku.
- Pierwsza zmiana zapisuje nowe rozmiary i położenia całego formularza, o czym informuje pasek stanu. Spodziewaj się jednej dużej różnicy dla każdego takiego formularza. Jedno **Cofnij** przywraca wszystko.
- Te formularze zachowują swoje liczby: formularze lokalizowalne, formularze pochodne od innego formularza, formularze z własną czcionką i wszystkie formularze projektu dla .NET Framework lub z `ApplicationDefaultFont`.

Wynika to z kodu programu i jego testów. Nie wypróbowałem tego w środowisku IDE.

### Dwukrotne kliknięcie kontrolki {#double-click}

Dwukrotne kliknięcie kontrolki w projekcie tworzy procedurę obsługi jej domyślnego zdarzenia albo ją znajduje i otwiera kod. W formularzu działa to też dla składnika pod formularzem, na przykład zdarzenia `Tick` obiektu `Timer`.

W oknie WPF przycisk dostaje `Click`, a lista `SelectionChanged`. Tekst `TextBlock`, `Label`, `TextBox` i elementu menu edytuje się zamiast tego w miejscu. Tekst przycisku zmień w panelu Właściwości.

Wynika to ze źródeł projektantów. Nie wypróbowałem tego myszą.

### Co wypróbowano {#what-was-tried}

W obu projektantach przeciąganie i kliknięcie zaznaczające wykonano rzeczywistymi danymi wejściowymi wskaźnika. Zmianę właściwości i zdarzenie uruchomiono przez akcje automatyzacji środowiska IDE, a nie myszą w panelu Właściwości.

## Jeśli widok projektu jest pusty {#if-the-design-view-is-empty}

Najpierw zbuduj rozwiązanie. Projektant wczytuje program utworzony przez budowanie, więc projekt, który nigdy nie był budowany, nie ma czego pokazać.
