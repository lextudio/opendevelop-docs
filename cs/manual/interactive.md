# C# Interactive a F# Interactive

Interaktivní okno spouští kód tak, jak ho zadáváte, bez projektu. Použijte ho k vyzkoušení výrazu nebo několika řádků ze souboru. OpenDevelop má **C# Interactive** a **F# Interactive**, obě v panelu [**Terminál**](terminal.md).

Obě jsou součástí OpenDevelopu od verze 6.0.0. Starší verze nemají C# Interactive a jejich F# Interactive potřebuje `fsi.exe` z .NET Framework, takže v macOS a Linuxu nefunguje.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Chcete-li kroky provádět přímo v IDE, použijte průvodce: [Vyzkoušejte C# hned](walkthroughs/csharp-interactive.md), [Naučte se F#](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Otevření {#open}

Zvolte **Zobrazení > C# Interactive** nebo **Zobrazení > F# Interactive**. Běží se sadou .NET SDK vybranou v části **Nástroje > Možnosti > .NET SDK**, viz [sady .NET SDK](dotnet-sdks.md). Pracuje ve složce otevřeného řešení nebo v otevřené složce.

Spouští to kód, takže se nespustí, dokud je složka v Omezeném režimu. Viz [Důvěryhodnost pracovního prostoru](workspace-trust.md).

## Zadávání kódu {#enter-code}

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

- V C# vynechejte poslední středník a uvidíte hodnotu výrazu. Řádek se středníkem nezobrazí nic.
- To, co definujete, zůstává k dispozici pro další vstupy.
- Neúplný vstup pokračuje na dalším řádku, který začíná tečkou. Spustí se, až bude úplný.
- C# Interactive zná obory názvů nového konzolového projektu, takže `List<int>` nebo `File` nepotřebují `using`.
- V F# ukončete vstup pomocí `;;`.

## Odeslání kódu z editoru {#send-code}

Vyberte kód v souboru C# nebo F# a stiskněte **Alt+Enter**, nebo zvolte **Odeslat do C# Interactive** či **Odeslat do F# Interactive** v nabídce po kliknutí pravým tlačítkem v editoru nebo v nabídce **Úpravy**. Na Macu je Alt klávesa Option.

Bez výběru OpenDevelop odešle řádek s kurzorem a přesune kurzor na další řádek, takže opakovaným stisknutím klávesy můžete projít celý soubor. Okno se otevře, pokud ještě otevřené není, a klávesnice zůstane v editoru. U F# OpenDevelop doplní `;;`.

C# Interactive nezná váš projekt: nemá žádné odkazy na vlastní typy projektu ani na jeho balíčky.

## Příkazy C# Interactive {#commands}

| Příkaz nebo klávesa | Co dělá |
|---|---|
| `#help` | Vypíše příkazy a zobrazí složku a verzi .NET |
| `#reset` | Zapomene všechno a začne znovu |
| `#clear` | Vymaže obrazovku |
| `#r "path.dll"` | Přidá odkaz |
| `#load "file.csx"` | Spustí soubor v okně |
| `#exit` | Ukončí ho |
| Tab | Doplní název |
| Alt+šipka nahoru, Alt+šipka dolů | Dřívější a pozdější vstupy |
| Ctrl+C | Zastaví běžící kód |

Pokud se kód po Ctrl+C nezastaví do dvou sekund, C# Interactive se spustí znovu a jeho proměnné se ztratí. To způsobí nekonečná smyčka.

F# Interactive je `dotnet fsi` ze sady SDK. `#help;;` vypíše jeho příkazy a `#quit;;` ho ukončí. Chcete-li spustit nový, znovu odešlete kód.

Chcete-li se zastavovat na zarážkách, laďte místo toho soubor: viz [aplikace C# založené na souboru](projects.md#file-based-apps).

## Co jsem vyzkoušel {#what-i-tried}

V macOS s čipem Apple a .NET SDK 11 s testovací verzí 6.0.0: obě okna, Alt+Enter po řádcích v obou jazycích, chybu C# a výjimku, `#help`, Ctrl+C v nekonečné smyčce a nové spuštění F# Interactive po `#quit;;`. Nezkoušel jsem `#r`, `#load`, `#reset`, doplňování ani Windows a Linux.
