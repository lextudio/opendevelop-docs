<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Program fordítása más nyelvre

Tartsa egy program szövegeit külön fájlban, és fordítsa le őket a „Fordítások” lapon.

Ez az IDE **Program fordítása más nyelvre** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Program létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

## 2. A szövegek fájlba helyezése {#texts}

Kattintson a jobb gombbal a projektre, válassza a Hozzáadás > Új elem parancsot, és hozzon létre egy üres erőforrásfájlt Text.resx néven. Nyissa meg szövegként, és írja be ezeket a sorokat a \</root> fölé:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Ezután jelölje késznek ezt a lépést.

## 3. Nyelv hozzáadása {#language}

Hozzon létre egy második üres erőforrásfájlt Text.fr.resx néven. A .resx előtti betűk adják meg a nyelvet; az fr a francia.

Ezután jelölje késznek ezt a lépést.

## 4. Fordítás {#translate}

Nyissa meg a Text.fr.resx fájlt, és válassza a „Fordítások” lapját. A Greeting „Lefordítatlan” állapotban szerepel. Jelölje ki, írja be a fordítást, és mentse a fájlt:

```text
Bonjour, {0} !
```

Ha kihagyja a kapcsos zárójelben lévő részt, a „Fordítások” lap problémát jelez.

Ezután jelölje késznek ezt a lépést.

## 5. A fordítás használata {#run}

Cserélje le a Program.cs (Program.vb) szövegét ezekre a sorokra, és nyomja le az F5 billentyűt. A program franciául köszön:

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

A CurrentUICulture sora nélkül a program a rendszer nyelvét követi.

## 6. További tanulás {#more}

Egy fordítási projekt egyetlen listában mutatja sok fájl szövegeit, egységesen tartja a kifejezéseket, és rögzíti, ki ellenőrzött egy szöveget.

[Kézikönyv megnyitása](../../../manual/translation-projects.md)

## További információ {#read-more}

- [Translate .resx files](../../../manual/translator.md)
