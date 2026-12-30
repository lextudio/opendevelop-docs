<!-- Wygenerowano z OpenDevelop przez scripts/generate-walkthroughs.mjs. Nie edytuj: zmień tekst w środowisku IDE. -->

# Generuj kod za pomocą szablonu

Niech szablon T4 napisze kod, którego ręczne pisanie byłoby żmudne.

To jest przewodnik **Generuj kod za pomocą szablonu** ze środowiska IDE. Tam **Pomoc > Przewodniki** pokazuje te same kroki i zaznacza te, które już wykonano. Nie ma go w wersji internetowej.

## 1. Utwórz program {#create}

Wybierz Plik > Nowy > Rozwiązanie. W oknie wybierz „Aplikacja konsoli” (Console App), podaj nazwę i utwórz rozwiązanie.

## 2. Napisz szablon {#template}

Kliknij projekt prawym przyciskiem myszy w panelu „Projekty” i wybierz Dodaj > Nowy element. Wybierz „Text Template (.tt)”, nadaj nazwę Planets.tt i zastąp tekst pliku tymi wierszami:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

Tekst między \<# a #> to kod C#, który jest wykonywany. Cała reszta trafia do wyniku.

Zapisz plik, a następnie oznacz ten krok jako wykonany.

## 3. Uruchom szablon {#process}

Polecenie uruchamia wszystkie szablony rozwiązania i zapisuje Planets.cs obok Planets.tt. Zapisanie szablonu robi to samo.

Przycisk w środowisku IDE: **Przetwórz szablony T4**

## 4. Użyj wygenerowanego kodu {#use}

Zastąp tekst pliku Program.cs tym wierszem i naciśnij F5. Program wypisuje Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Dodaj planetę do szablonu i zapisz go, a pojawi się ona także w klasie. Nigdy nie zmieniaj Planets.cs ręcznie.

## Więcej informacji {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
