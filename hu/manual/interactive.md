# C# és F# Interactive

Egy interaktív ablak beírás közben futtatja a kódot, projekt nélkül. Használja egy kifejezés vagy egy fájl néhány sora kipróbálására. Az OpenDevelopban van **C# Interactive** és **F# Interactive**, mindkettő a [**Terminál**](terminal.md) panelen.

Mindkettő a 6.0.0-tól része az OpenDevelopnak. A régebbi verziókban nincs C# Interactive, az F# Interactive pedig a .NET Framework `fsi.exe` programját igényli, ezért macOS-en és Linuxon nem működik.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [A C# azonnali kipróbálása](walkthroughs/csharp-interactive.md), [Ismerkedés az F# nyelvvel](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Megnyitás {#open}

Válassza a **Nézet > C# Interactive** vagy a **Nézet > F# Interactive** parancsot. Az **Eszközök > Beállítások > .NET SDK** lapon kiválasztott .NET SDK-val fut, lásd: [.NET SDK-k](dotnet-sdks.md). A megnyitott megoldás mappájában vagy a megnyitott mappában dolgozik.

Ez kódot futtat, ezért nem indul el, amíg a mappa Korlátozott módban van. Lásd: [Munkaterület-megbízhatóság](workspace-trust.md).

## Kód beírása {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- C#-ban hagyja el az utolsó pontosvesszőt, hogy lássa egy kifejezés értékét. A pontosvesszős sor semmit sem mutat.
- Amit definiál, a következő bejegyzésekben is elérhető marad.
- A nem teljes bejegyzés a következő sorban folytatódik, amely ponttal kezdődik. Akkor fut le, amikor teljes.
- A C# Interactive ismeri egy új konzolprojekt névtereit, ezért a `List<int>` vagy a `File` nem igényel `using` direktívát.
- F#-ban a bejegyzést `;;` jellel zárja le.

## Kód küldése a szerkesztőből {#send-code}

Jelöljön ki kódot egy C#- vagy F#-fájlban, és nyomja le az **Alt+Enter** billentyűkombinációt, vagy válassza a szerkesztő jobb gombos menüjében vagy a **Szerkesztés** menüben a **Küldés a C# Interactive-nak** vagy a **Küldés az F# Interactive-nak** parancsot. Macen az Alt az Option billentyű.

Kijelölés nélkül az OpenDevelop a kurzor sorát küldi el, és a kurzort a következő sorra viszi, így a billentyű ismételt lenyomásával végigmehet egy fájlon. Az ablak megnyílik, ha még nincs nyitva, a billentyűzet pedig a szerkesztőben marad. F# esetén az OpenDevelop hozzáadja a `;;` jelet.

A C# Interactive nem ismeri a projektjét: nincsenek hivatkozásai a projekt saját típusaira és csomagjaira.

## A C# Interactive parancsai {#commands}

| Parancs vagy billentyű | Mit tesz |
|---|---|
| `#help` | Felsorolja a parancsokat, és mutatja a mappát és a .NET verzióját |
| `#reset` | Mindent elfelejt, és újrakezdi |
| `#clear` | Kiüríti a képernyőt |
| `#r "path.dll"` | Hivatkozást ad hozzá |
| `#load "file.csx"` | Lefuttat egy fájlt az ablakban |
| `#exit` | Befejezi |
| Tab | Kiegészít egy nevet |
| Alt+Fel, Alt+Le | Korábbi és későbbi bejegyzések |
| Ctrl+C | Leállítja a futó kódot |

Ha a kód a Ctrl+C után két másodpercen belül nem áll le, a C# Interactive újraindul, és a változói elvesznek. Egy végtelen ciklus ezt okozza.

Az F# Interactive az SDK `dotnet fsi` programja. A `#help;;` felsorolja a parancsait, a `#quit;;` befejezi. Küldjön újra kódot egy új indításához.

Ha töréspontoknál szeretne megállni, inkább a fájlban végezzen hibakeresést: lásd: [Fájlalapú C#-alkalmazások](projects.md#file-based-apps).

## Amit kipróbáltam {#what-i-tried}

Apple-chipes macOS-en, .NET SDK 11-gyel, a 6.0.0 egyik tesztverziójával: mindkét ablakot, az Alt+Enter soronkénti küldést mindkét nyelven, egy C#-hibát és egy kivételt, a `#help` parancsot, a Ctrl+C-t végtelen ciklusban, valamint az F# Interactive újraindítását `#quit;;` után. Nem próbáltam ki a `#r`, `#load`, `#reset` parancsot, a kódkiegészítést, a Windowst és a Linuxot.
