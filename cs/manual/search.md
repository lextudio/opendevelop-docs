# Hledání

**Hledat > Najít...** (Ctrl+Shift+F) otevře okno **Hledat v souborech**. Hledá text v souborech vašeho řešení a shody zobrazuje v panelu **Výsledky hledání**. Přejmenování symbolu popisuje stránka [Úpravy kódu](editor.md).

Tyto kroky byly vyzkoušeny v macOS s ukázkou TipCalculator ze stránky [Váš první program s OpenAvalon](../ui-framework/first-program.md). Okno a možnosti byly znovu vyzkoušeny v testovací verzi 6.0.0, jak je uvedeno níže; dřívější testy proběhly ve verzi 5.9.8.

## Okno Hledat v souborech {#the-find-in-files-window}

![Okno Hledat v souborech](../../manual/images/find-in-files.png)

| Pole | Co dělá |
|---|---|
| **Co hledat** | Hledaný text. Seznam si pamatuje dřívější hledání. |
| **Kde hledat** | Kde hledat: **aktuální dokument**, **aktuální výběr**, **všechny otevřené dokumenty**, **celý projekt** nebo **celé řešení**. |
| **Typy souborů** | Vzor názvu souboru, na začátku `*.*`. |
| **Rozlišovat velikost písmen** | Rozlišuje `Percent` od `percent`. Bez této volby se shodují obě. |
| **Pouze celá slova** | Najde text jen jako celé slovo. |
| **Použít regulární výrazy** | Čte text jako regulární výraz. |

**Najít vše** spustí hledání a vypíše všechny shody. **Najít další** není k dispozici, dokud nenapíšete text. Ve verzi 6.0 jsem napsal `Percent` a třikrát stiskl **Najít další**. Editor pokaždé vybral další shodu, bez Rozlišovat velikost písmen: `percent` na řádku 8, `Percent` na řádku 18 a `percent` na řádku 20 souboru `Tip.cs`. Okno mezitím zůstalo otevřené. Po zavření okna jsem z testovacího nástroje jednou poslal F3; výběr se neposunul, ale nástroj nemusí klávesu posílat tak jako klávesnice, takže F3 a **Hledat > Najít další** nejsou potvrzeny.

Názvy v poli **Kde hledat** pocházejí ze zdrojového kódu OpenDevelopu; okno zobrazilo pět položek a hledání v celém řešení bylo vyzkoušeno. Volby byly vyzkoušeny testovacím příkazem, který provede stejné hledání v otevřených souborech, na kopii ukázky se souborem `Words.cs`, jehož první řádek je `// Percent percent PERCENT PercentX xPercent`:

- Bez **Rozlišovat velikost písmen** hledání `Percent` našlo všechny zápisy včetně `PercentX` a `xPercent`. S touto volbou jen přesný zápis.
- **Pouze celá slova** vynechalo `PercentX` a `xPercent`. Se zapnutým také **Rozlišovat velikost písmen** se našlo jen přesné celé slovo.
- S volbou **Použít regulární výrazy** našlo `a.b` výrazy `a.b`, `a1b` a `a+b`. Bez ní jen `a.b`. Vzor s chybějící závorkou `(` dal chybu „Invalid pattern '(' at offset 1. Not enough )'s.“ a žádné výsledky.
- **Typy souborů**: ve verzi 5.9.8 nemělo toto pole v testu žádný účinek. Ve verzi 6.0 tentýž testovací příkaz spuštěný pro celé řešení i pro otevřené soubory našel shody v souborech `.cs` a `.xaml` s `*.*` a s `*.cs;*.xaml`, jen v souborech `.cs` s `*.cs`, jen v souborech `.xaml` s `*.xaml` a nic s `*.txt`. Potom jsem tytéž vzory vložil do pole **Typy souborů** samotného okna a stiskl **Najít vše**. Panel Výsledky hledání zobrazil 6 shod pro `*.cs`, 2 pro `*.xaml`, 8 pro `*.cs;*.xaml` a žádnou pro `*.txt`.


## Panel Výsledky hledání {#the-search-results-pad}

Stiskněte **Najít vše** a v dolní části okna se otevře panel **Výsledky hledání**.

![Panel Výsledky hledání se shodami pro Percent](../../manual/images/search-results.png)

Horní řádek říká, co se hledalo a kolik shod je v kolika souborech, například „Occurrences of 'Percent' (8 occurrences in 2 files)“. Každá shoda je řádek s číslem řádku a sloupce v závorkách, textem řádku se shodou tučně a souborem. Bez **Rozlišovat velikost písmen** hledání `Percent` našlo také `percent`.

Položka **Nástroje** nabídky Okno uvádí panel Výsledky hledání (na této verzi nevyzkoušeno). Dvě tlačítka se šipkou na konci panelu nástrojů panelu rozbalí a sbalí všechny skupiny. Dvě tlačítka s ikonou lupy na začátku vyzkoušena nebyla.

## Nahrazování {#replace}

**Hledat > Nahradit...** (Ctrl+H) je totéž okno pro změnu textu. Nahrazování jsem vyzkoušel testovacím příkazem, který dělá stejnou práci na textu v otevřeném editoru a soubor neukládá:

- Regulární výraz se skupinou, `foo\((\d+)\)` nahrazený výrazem `bar[$1]`, změnil `foo(1)` na `bar[1]` a `foo(22)` na `bar[22]`.
- S volbami **Rozlišovat velikost písmen** a **Pouze celá slova** změnilo nahrazení `Percent` za `Q` jen jediné samostatné `Percent`, ne `percent`, `PERCENT`, `PercentX` ani `xPercent`.

Samotné okno s tlačítky **Nahradit** a **Nahradit vše** pro tuto stránku otevřeno nebylo.
