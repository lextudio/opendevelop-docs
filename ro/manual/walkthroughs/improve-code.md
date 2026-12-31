<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Citiți și îmbunătățiți codul

Orientați-vă în cod, redenumiți o metodă peste tot și lăsați editorul să modifice codul în locul dumneavoastră.

Acesta este ghidul pas cu pas **Citiți și îmbunătățiți codul** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți.

## 1. Creează un program {#create}

Creați un program de consolă în C# și înlocuiți textul din Program.cs cu aceste linii:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Mergeți la definiție {#definition}

Țineți apăsat Ctrl și faceți clic pe Sum în linia care începe cu Console. Cursorul trece la metodă. F12 face același lucru.

Apoi marcați acest pas ca terminat.

## 3. Aflați unde este folosit ceva {#references}

Puneți cursorul pe items și apăsați Shift+F12. Panoul „Rezultatele căutării” listează toate utilizările din soluție. Un dublu clic vă duce acolo.

Apoi marcați acest pas ca terminat.

## 4. Redenumiți o metodă {#rename}

Puneți cursorul pe Sum, apăsați Ctrl+R, Ctrl+R și introduceți Total. Se schimbă și apelul, în fiecare fișier al soluției.

Apoi marcați acest pas ca terminat.

## 5. Folosiți becul {#bulb}

Puneți cursorul pe foreach. Apare un bec; faceți clic pe el pentru a vedea ce poate modifica editorul în locul dumneavoastră, de exemplu să transforme bucla într-o buclă for. Ctrl+Z anulează modificarea.

Apoi marcați acest pas ca terminat.

## 6. Faceți ordine {#format}

Ștergeți câteva spații de la începutul liniilor și apăsați Ctrl+K, Ctrl+D. Editorul le pune la loc. Din „Instrumente > Opțiuni > Editor de text > Comportament” puteți face ca acest lucru să se întâmple la fiecare salvare.

Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [Editarea codului](../editor.md)
