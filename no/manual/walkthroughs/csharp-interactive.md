<!-- Laget fra OpenDevelop av scripts/generate-walkthroughs.mjs. Ikke rediger: endre teksten i IDE-en. -->

# Prøv C# med en gang

Kjør enkeltlinjer med C# uten et prosjekt, og send kode fra en fil.

Dette er gjennomgangen **Prøv C# med en gang** i IDE-en. Der viser **Hjelp > Gjennomganger** de samme trinnene og krysser av det du har gjort. Den finnes ikke i nettversjonen.

## 1. Åpne C# Interactive {#open}

C# Interactive åpnes i panelet "Terminal" og kjører hver linje etter hvert som du skriver den inn.

Knapp i IDE-en: **C# Interactive**

## 2. Se på verdier {#values}

Skriv inn disse linjene og trykk på Enter etter hver av dem:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

Den andre linjen viser 55. Uten semikolon på slutten viser C# Interactive verdien av linjen.

Merk deretter trinnet som fullført.

## 3. Skriv en funksjon {#function}

Skriv inn disse linjene. Når det du har skrevet, ikke er fullstendig, fortsetter det på neste linje:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Den siste linjen viser "cba". Det du definerer, er tilgjengelig for de neste linjene.

Merk deretter trinnet som fullført.

## 4. Send kode fra en fil {#send}

Åpne en C#-fil, merk noen linjer og trykk på Alt+Enter. C# Interactive kjører dem. Det kjenner verken de andre filene i prosjektet eller pakkene det bruker.

Merk deretter trinnet som fullført.

## 5. Bli kjent med kommandoene {#commands}

\#help viser kommandoene, #reset glemmer alt, Tab fullfører et navn, Alt+Up henter fram noe du skrev tidligere, og Ctrl+C stopper kode som kjører for lenge.

Merk deretter trinnet som fullført.

## Les mer {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
