# Twój pierwszy program OpenAvalon {#your-first-librewpf-program}

<a id="第一个-librewpf-程序"></a><a id="你的第一個-librewpf-程式"></a>

Ta strona tworzy małe okno i je uruchamia. Kroki są takie same w Windows, macOS i Linux.

Potrzebujesz OpenDevelop 6.0.0 lub nowszego oraz zestawu .NET 10 SDK lub nowszego; zobacz [Instalowanie OpenDevelop](../manual/installation.md). Pakiety pochodzą z nuget.org, więc nie trzeba niczego więcej konfigurować. Czym jest platforma, mówi strona [OpenAvalon](openavalon.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Twój pierwszy program WPF](../manual/walkthroughs/first-wpf-program.md), [Pokaż dane w oknie WPF](../manual/walkthroughs/wpf-data-and-styles.md).
<!-- /walkthroughs -->

## Tworzenie projektu {#create-the-project}

1. Wybierz **Plik > Nowy > Rozwiązanie**.
2. Wpisz `openavalon` w polu wyszukiwania i zaznacz **WPF Application** OpenAvalon dla C#.
3. Wpisz nazwę projektu `HelloWpf` i wybierz lokalizację.
4. Ustaw opcję **Framework** na posiadaną wersję .NET.
5. Wybierz **Utwórz**.

## Użycie zamiast tego projektu WPF firmy Microsoft {#switch-to-librewpf}

Drugi szablon **WPF Application** tworzy projekt dla WPF firmy Microsoft, który działa tylko w Windows. Zmienia to jeden wiersz: kliknij projekt w panelu **Projekty** prawym przyciskiem myszy, wybierz **Edytuj plik projektu** i zmień pierwszy wiersz z `<Project Sdk="Microsoft.NET.Sdk">` na:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Liczba po ukośniku to wersja. Nowsze wymienia [nuget.org](https://www.nuget.org/packages/OpenAvalon.Sdk). Więcej na ten temat w [Migrowaniu programu](migrating.md).

## Dodawanie tekstu {#add-some-text}

Otwórz `MainWindow.xaml` i zastąp jego ostatnie wiersze, od `Title`, następującymi:

```xml
        Title="MainWindow" Height="200" Width="360">
    <Grid>
        <TextBlock Text="Hello from OpenAvalon" FontSize="24"
                   HorizontalAlignment="Center" VerticalAlignment="Center" />
    </Grid>
</Window>
```

## Budowanie i uruchamianie {#build-and-run}

1. Wybierz **Buduj > Buduj rozwiązanie**. Pierwsze budowanie pobiera pakiety, co może potrwać kilka minut.
2. Zaznacz kartę **Projekt** pliku `MainWindow.xaml`. Pokazuje okno z Twoim tekstem:

   ![Widok projektu pokazuje okno z tekstem](../../ui-framework/images/first-program.png)

3. Wybierz **Debugowanie > Uruchom bez debugera**. Otwiera się okno.

Do czasu pierwszego budowania edytor może oznaczać typy WPF i inne nazwy jako błędy. Budowanie pobiera pakiety i tworzy brakujący kod, a oznaczenia wtedy znikają.

## Następne kroki {#next-steps}

- [Zmigruj program, który już masz](migrating.md).
- [Edytowanie kodu](../manual/editor.md) i [Debugowanie](../manual/debugging.md) działają tak jak w każdym innym projekcie.

Wypróbowałem projekt z tego szablonu w testowej wersji 6.0.0 w macOS z procesorem Apple silicon i .NET 11, przez automatyzację środowiska IDE: otworzył się w projektancie i uruchomił. Projekt utworzyłem w wierszu polecenia, a nie w oknie dialogowym. Z OpenAvalon 12.0.0-preview.242 tylko go zbudowałem w macOS. W Windows nowy projekt zbudowano i uruchomiono z 12.0.0-preview.225. Linux nie wypróbowałem.
