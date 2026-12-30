<!-- Gegenereerd uit OpenDevelop door scripts/generate-walkthroughs.mjs. Niet bewerken: wijzig de tekst in de IDE. -->

# Uw eerste consoleprogramma

Schrijf een spel waarin u een getal raadt, speel het en kijk erin.

Dit is de rondleiding **Uw eerste consoleprogramma** van de IDE. Daar toont **Help > Rondleidingen** dezelfde stappen en wordt aangevinkt wat u hebt gedaan.

## 1. Een consoleprogramma maken {#create}

Kies "Console App", voer een naam in en maak de oplossing.

Knop in de IDE: **Nieuwe oplossing**

## 2. Het spel schrijven {#write}

Open Program.cs vanuit het venster "Projecten" en vervang de tekst door deze regels:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("Een getal van 1 tot 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Te klein" : guess > secret ? "Te groot" : "Goed!");
}
```

## 3. Het programma uitvoeren {#run}

Druk op F5. Het programma vraagt een getal in het venster "Terminal". Klik daar, typ een getal en druk op Enter, tot het klopt.

Knop in de IDE: **Foutopsporing starten**

## 4. Stoppen bij een onderbrekingspunt {#breakpoint}

Klik in de marge links van de regel met int.TryParse om een onderbrekingspunt in te stellen en druk op F5. Het programma stopt op deze regel. Wijs secret aan en u kent het getal voordat u raadt. F5 gaat door, F10 gaat naar de volgende regel.

## Meer lezen {#read-more}

- [Uw eerste project](../first-project.md)
- [Foutopsporing](../debugging.md)
