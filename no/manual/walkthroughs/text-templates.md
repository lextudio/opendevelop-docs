<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Generer kode med en mal

La en T4-mal skrive kode som det ville vært kjedelig å skrive for hånd.

Dette er gjennomgangen **Generer kode med en mal** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Opprett et program {#create}

Velg "Fil > Ny > Løsning". I vinduet velger du "Console App", skriver inn et navn og oppretter løsningen.

## 2. Skriv malen {#template}

Høyreklikk på prosjektet i panelet "Prosjekter" og velg "Legg til > Nytt element". Velg "Text Template (.tt)", kall det Planets.tt og erstatt teksten i filen med disse linjene:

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

Tekst mellom \<# og #> er C#-kode som kjøres. Alt annet havner i resultatet.

Lagre filen, og marker deretter trinnet som fullført.

## 3. Kjør malen {#process}

Kommandoen kjører alle malene i løsningen og skriver Planets.cs ved siden av Planets.tt. Det samme skjer når du lagrer malen.

Knapp i IDE-en: **Behandle T4-maler**

## 4. Bruk den genererte koden {#use}

Erstatt teksten i Program.cs med denne linjen og trykk på F5. Programmet skriver ut Earth:

```csharp
Console.WriteLine(Planets.Earth);
```

Legg til en planet i malen og lagre den, så har klassen den også. Endre aldri Planets.cs for hånd.

## Les mer {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
