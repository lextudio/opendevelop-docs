<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Generera kod med en mall

Låt en T4-mall skriva kod som skulle vara tråkig att skriva för hand.

Det här är genomgången **Generera kod med en mall** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Skapa ett program {#create}

Välj "Arkiv > Nytt > Lösning". Välj "Console App" i fönstret, ange ett namn och skapa lösningen.

## 2. Skriv mallen {#template}

Högerklicka på projektet i panelen "Projekt" och välj "Lägg till > Nytt objekt". Välj "Text Template (.tt)", ge det namnet Planets.tt och ersätt texten i filen med de här raderna:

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

Text mellan \<# och #> är C#-kod som körs. Allt annat hamnar i resultatet.

Spara filen och markera sedan steget som klart.

## 3. Kör mallen {#process}

Kommandot kör alla mallar i lösningen och skriver Planets.cs bredvid Planets.tt. Samma sak händer när du sparar mallen.

Knapp i IDE:n: **Bearbeta T4-mallar**

## 4. Använd den genererade koden {#use}

Ersätt texten i Program.cs med den här raden och tryck på F5. Programmet skriver ut Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Lägg till en planet i mallen och spara den, så har klassen den också. Ändra aldrig Planets.cs för hand.

## Läs mer {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
