<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Pokaż dane w oknie WPF

Powiąż kontrolki z danymi, nadaj im wspólny wygląd i pokaż listę.

To jest przewodnik **Pokaż dane w oknie WPF** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz projekt WPF {#create}

Wybierz aplikację WPF, podaj nazwę i utwórz rozwiązanie. „OpenAvalon WPF Application” działa w systemach Windows, macOS i Linux.

Przycisk w środowisku IDE: **Nowe rozwiązanie**

## 2. Powiąż jedną kontrolkę z drugą {#bind}

Otwórz MainWindow.xaml i wpisz te wiersze między \<Grid> a \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Powiązanie łączy właściwość z danymi; tutaj tekst zmienia się zgodnie z tym, co ktoś wpisuje w polu powyżej.

## 3. Nadaj wszystkim tekstom ten sam wygląd {#style}

Dodaj te wiersze nad \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Styl bez nazwy obowiązuje dla każdego TextBlock, który umieścisz w oknie. Lista, którą dodasz później, ma własny szablon i styl na niego nie działa. Widok projektanta od razu pokazuje zmianę.

Następnie oznacz ten krok jako wykonany.

## 4. Daj oknu dane {#data}

Otwórz kod okna. W C# dodaj te wiersze pod InitializeComponent, a w Visual Basic dodaj je wewnątrz klasy.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

Kontrolki okna szukają swoich danych w jego DataContext.

Następnie oznacz ten krok jako wykonany.

## 5. Pokaż je na liście {#list}

W MainWindow.xaml dodaj te wiersze nad \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Szablon określa wygląd jednego elementu. W projektancie lista jest pusta, ponieważ program nie jest uruchomiony.

Następnie oznacz ten krok jako wykonany.

## 6. Włącz generator kodu źródłowego XAML {#generator}

Dwa następne kroki wymagają języka C# i generatora kodu źródłowego XAML z OpenAvalon, który podczas kompilacji zamienia XAML na C#. W projekcie Visual Basic lub w projekcie dla WPF firmy Microsoft pomiń je.

W panelu Projekty kliknij projekt prawym przyciskiem myszy i wybierz „Edytuj plik projektu”. Dodaj ten wiersz wewnątrz \<PropertyGroup> i zapisz plik:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Generator jest w wersji zapoznawczej.

## 7. Pisz C# w XAML {#expression}

W pliku MainWindow.xaml dodaj ten wiersz nad \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

To, co następuje po \{=, jest wyrażeniem C#. Jest obliczane raz, podczas tworzenia okna; dla wartości, która się zmienia, użyj powiązania.

Następnie oznacz ten krok jako ukończony.

## 8. Powiąż za pomocą x:Bind {#xbind}

Dodaj te wiersze do klasy okna w jego kodzie:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

W pliku MainWindow.xaml dodaj te wiersze nad \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind czyta z samego okna, a nie z jego DataContext, i może wywołać metodę dla zdarzenia. Kompilacja to sprawdza: wpisz błędnie UserName, a zatrzyma się i wskaże wiersz. Domyślnie wartość jest odczytywana raz; dla wartości, która się zmienia, dodaj Mode=OneWay.

Następnie oznacz ten krok jako ukończony.

## 9. Uruchom program {#run}

Naciśnij F5. Pisz w polu, a tekst poniżej będzie się zmieniał. Lista pokazuje Basil i Mint. Po trzech ostatnich krokach zobaczysz także dzień tygodnia i swoją nazwę użytkownika, a przycisk opróżni pole.

Przycisk w środowisku IDE: **Rozpocznij debugowanie**

## Więcej informacji {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
