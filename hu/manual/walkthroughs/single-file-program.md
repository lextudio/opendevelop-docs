<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# C# egyetlen fájlban

Írjon, futtasson és hibakeressen projekt nélküli programot.

Ez az IDE **C# egyetlen fájlban** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Hozza létre a fájlt {#create}

Válassza a „C# File-Based App” sablont, és mentse a fájlt hello.cs néven egy üres mappába.

Gomb az IDE-ben: **Új fájl**

## 2. Írja meg a programot {#write}

Cserélje le a fájl szövegét ezekre a sorokra, és mentse:

```csharp
string name = args.Length > 0 ? args[0] : "world";
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: Hello, {name}!");
```

## 3. Futtassa {#run}

Kattintson a jobb gombbal a szerkesztőben, és válassza a „Fájlalapú alkalmazás futtatása” parancsot, vagy használja ezt a gombot. A kimenet a „Terminál” panelen jelenik meg.

Gomb az IDE-ben: **Fájlalapú alkalmazás futtatása**

## 4. Álljon meg egy töréspontnál {#breakpoint}

Kattintson a margóra a Console.WriteLine sorától balra, hogy töréspontot állítson be, majd indítsa el a hibakeresőt ezzel a gombbal. Amikor a program megáll, nézze meg az i és a name változót a „Helyi változók” panelen (Nézet > Hibakeresés > Helyi változók). Az F10 a következő sorra lép, az F5 folytatja.

Gomb az IDE-ben: **Fájlalapú alkalmazás hibakeresése**

## 5. Adjon át neki egy argumentumot {#arguments}

Válassza a Hibakeresés > Fájlalapú alkalmazás indítási beállításai parancsot. A megnyíló fájlban állítsa be az argumentumokat, mentse, és futtassa újra a programot:

```json
"commandLineArgs": "Ada"
```

## 6. Használjon NuGet-csomagot {#package}

Írja ezt a két sort a hello.cs elejére:

```csharp
#:package Humanizer@2.14.1
using Humanizer;
```

Adja hozzá ezt a sort a végéhez, és futtassa újra a programot:

```csharp
Console.WriteLine(TimeSpan.FromMinutes(90).Humanize(2));
```

## 7. Alakítsa projektté {#convert}

Amikor a program kinövi az egy fájlt, ez a gomb egy projektet ír a mellette lévő mappába. A fájlja változatlan marad.

Gomb az IDE-ben: **Fájlalapú alkalmazás átalakítása projektté**

## További információ {#read-more}

- [C# files without a project](../../../features/csharp-scripts.md)
- [Projektek és megoldások](../projects.md#file-based-apps)
