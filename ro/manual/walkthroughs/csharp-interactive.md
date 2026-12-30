<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Încercați C# imediat

Rulați linii C# individuale fără proiect și trimiteți cod dintr-un fișier.

Acesta este ghidul pas cu pas **Încercați C# imediat** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți C# Interactive {#open}

C# Interactive se deschide în panoul „Terminal” și rulează fiecare linie pe măsură ce o introduceți.

Buton în IDE: **C# Interactive**

## 2. Priviți valori {#values}

Introduceți aceste linii și apăsați Enter după fiecare:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

A doua linie arată 55. Fără punct și virgulă la sfârșit, C# Interactive arată valoarea liniei.

Apoi marcați acest pas ca terminat.

## 3. Scrieți o funcție {#function}

Introduceți aceste linii. O intrare incompletă continuă pe linia următoare:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Ultima linie arată "cba". Ceea ce definiți rămâne disponibil pentru liniile următoare.

Apoi marcați acest pas ca terminat.

## 4. Trimiteți cod dintr-un fișier {#send}

Deschideți un fișier C#, selectați câteva linii și apăsați Alt+Enter. C# Interactive le rulează. El nu cunoaște celelalte fișiere ale proiectului și nici pachetele lui.

Apoi marcați acest pas ca terminat.

## 5. Cunoașteți comenzile {#commands}

\#help listează comenzile, #reset uită totul, Tab completează un nume, Alt+Up readuce o intrare anterioară, iar Ctrl+C oprește codul care rulează prea mult.

Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
