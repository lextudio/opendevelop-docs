<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Przetłumacz program

Trzymaj teksty programu w osobnym pliku i tłumacz je w Tłumaczu.

To jest przewodnik **Przetłumacz program** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz program {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

## 2. Umieść teksty w pliku {#texts}

Kliknij projekt prawym przyciskiem myszy, wybierz Dodaj > Nowy element i utwórz pusty plik zasobów o nazwie Text.resx. Otwórz go jako tekst i dodaj te wiersze nad \</root>:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Następnie oznacz ten krok jako wykonany.

## 3. Dodaj język {#language}

Utwórz drugi pusty plik zasobów o nazwie Text.fr.resx. Litery przed .resx oznaczają język; fr to francuski.

Następnie oznacz ten krok jako wykonany.

## 4. Przetłumacz {#translate}

Otwórz Text.fr.resx i wybierz jego kartę „Tłumacz”. Greeting widnieje na liście jako „Nieprzetłumaczone”. Zaznacz tę pozycję, wpisz tłumaczenie i zapisz plik:

```text
Bonjour, {0} !
```

Jeśli pominiesz część w nawiasach klamrowych, Tłumacz zgłosi problem.

Następnie oznacz ten krok jako wykonany.

## 5. Użyj tłumaczenia {#run}

Zastąp tekst pliku Program.cs (Program.vb) tymi wierszami i naciśnij F5. Program wita się po francusku:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

Bez wiersza z CurrentUICulture program używa języka systemu.

## 6. Ucz się dalej {#more}

Projekt tłumaczenia pokazuje teksty z wielu plików na jednej liście, dba o jednolite terminy i zapisuje, kto sprawdził tekst.

[Otwórz podręcznik](../../../manual/translation-projects.md)

## Więcej informacji {#read-more}

- [Translate .resx files](../../../manual/translator.md)
