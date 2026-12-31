<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Afișați date într-o fereastră WPF

Legați controale de date, dați-le un aspect comun și afișați o listă.

Acesta este ghidul pas cu pas **Afișați date într-o fereastră WPF** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați un proiect WPF {#create}

Alegeți o aplicație WPF, introduceți un nume și creați soluția. „OpenAvalon WPF Application” rulează pe Windows, macOS și Linux.

Buton în IDE: **Soluție nouă**

## 2. Legați un control de altul {#bind}

Deschideți MainWindow.xaml și scrieți aceste linii între \<Grid> și \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

O legătură (binding) unește o proprietate cu niște date; aici, textul urmează ceea ce se scrie în caseta de deasupra.

## 3. Dați tuturor textelor același aspect {#style}

Adăugați aceste linii deasupra lui \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Un stil fără nume se aplică fiecărui TextBlock pe care îl puneți în fereastră. Lista pe care o veți adăuga mai târziu are propriul șablon, la care stilul nu ajunge. Vizualizarea de design arată imediat modificarea.

Apoi marcați acest pas ca terminat.

## 4. Dați ferestrei câteva date {#data}

Deschideți codul ferestrei. În C#, adăugați liniile sub InitializeComponent; în Visual Basic, adăugați-le în interiorul clasei.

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

Controalele unei ferestre își caută datele în DataContext-ul ei.

Apoi marcați acest pas ca terminat.

## 5. Afișați datele într-o listă {#list}

În MainWindow.xaml, adăugați aceste linii deasupra lui \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Șablonul stabilește cum arată un element. În designer lista este goală, pentru că programul nu rulează.

Apoi marcați acest pas ca terminat.

## 6. Activați generatorul de cod sursă XAML {#generator}

Următorii doi pași au nevoie de C# și de generatorul de cod sursă XAML din OpenAvalon, care compilează XAML în C# la compilare. Într-un proiect Visual Basic sau într-un proiect pentru WPF de la Microsoft, omiteți-i.

În panoul Proiecte, faceți clic dreapta pe proiect și alegeți „Editează fișierul de proiect”. Adăugați acest rând în \<PropertyGroup> și salvați fișierul:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Generatorul este o versiune preliminară.

## 7. Scrieți C# în XAML {#expression}

În MainWindow.xaml, adăugați acest rând deasupra lui \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

Ce urmează după \{= este o expresie C#. Este calculată o singură dată, la crearea ferestrei; pentru o valoare care se schimbă, folosiți o legare.

Apoi marcați acest pas ca finalizat.

## 8. Legați cu x:Bind {#xbind}

Adăugați aceste rânduri în clasa ferestrei, în codul ei:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

În MainWindow.xaml, adăugați aceste rânduri deasupra lui \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind citește din fereastra însăși, nu din DataContext-ul ei, și poate apela o metodă pentru un eveniment. Compilarea verifică: scrieți greșit UserName și compilarea se oprește, indicând rândul. Implicit, valoarea este citită o singură dată; adăugați Mode=OneWay pentru o valoare care se schimbă.

Apoi marcați acest pas ca finalizat.

## 9. Rulați programul {#run}

Apăsați F5. Scrieți în casetă, iar textul de dedesubt se schimbă odată cu ea. Lista arată Basil și Mint. Cu ultimii trei pași vedeți și ziua și numele dvs. de utilizator, iar butonul golește caseta.

Buton în IDE: **Pornește depanarea**

## Mai multe informații {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
