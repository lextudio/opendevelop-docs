<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# A C# azonnali kipróbálása

Futtasson egyes C#-sorokat projekt nélkül, és küldjön kódot egy fájlból.

Ez az IDE **A C# azonnali kipróbálása** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. A C# Interactive megnyitása {#open}

A C# Interactive a „Terminál” panelen nyílik meg, és azonnal futtat minden beírt sort.

Gomb az IDE-ben: **C# Interactive**

## 2. Értékek megtekintése {#values}

Írja be ezeket a sorokat, és mindegyik után nyomja le az Entert:

```csharp
var numbers = Enumerable.Range(1, 5);
numbers.Sum(n => n * n)
```

A második sor eredménye 55. Ha nincs a végén pontosvessző, a C# Interactive megmutatja a sor értékét.

Ezután jelölje késznek ezt a lépést.

## 3. Függvény írása {#function}

Írja be ezeket a sorokat. A befejezetlen bevitel a következő sorban folytatódik:

```csharp
string Reverse(string text)
{
    return new string(text.Reverse().ToArray());
}
Reverse("abc")
```

Az utolsó sor eredménye "cba". Amit definiál, a következő sorokban is elérhető marad.

Ezután jelölje késznek ezt a lépést.

## 4. Kód küldése fájlból {#send}

Nyisson meg egy C#-fájlt, jelöljön ki néhány sort, és nyomja le az Alt+Enter billentyűkombinációt. A C# Interactive futtatja őket. Nem ismeri a projekt többi fájlját, sem a csomagjait.

Ezután jelölje késznek ezt a lépést.

## 5. A parancsok megismerése {#commands}

A #help felsorolja a parancsokat, a #reset mindent elfelejt, a Tab kiegészít egy nevet, az Alt+Fel nyíl visszahoz egy korábbi bevitelt, a Ctrl+C pedig leállítja a túl sokáig futó kódot.

Ezután jelölje késznek ezt a lépést.

## További információ {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
