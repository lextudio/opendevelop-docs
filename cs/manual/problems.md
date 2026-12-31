# Chyby a úkoly

Dva panely uvádějí problémy a otevřenou práci ve vašem kódu: **Seznam chyb** pro to, co našel kompilátor, a **Seznam úkolů** pro komentáře jako `TODO`. Samotné sestavení popisuje stránka [Sestavování](building.md).

Tyto kroky byly vyzkoušeny v macOS v OpenDevelopu 5.9.8 s ukázkou TipCalculator ze stránky [Váš první program s OpenAvalon](../ui-framework/first-program.md). Kde se v textu píše 6.0, vyzkoušel jsem to znovu v testovací verzi 6.0.0.

## Seznam chyb {#error-list}

![Panel Seznam chyb se svými třemi tlačítky](../../manual/images/error-list-pad.png)

Panel má nahoře tři tlačítka. Každé ukazuje, kolik položek existuje: **Chyby**, **Upozornění** a **Zprávy**. Tabulka pod nimi má sloupce `!` (druh položky), **Řádek**, **Popis**, **Soubor** a **Cesta**.

Dva rozevírací seznamy seznam zužují:

| Rozevírací seznam | Volby |
|---|---|
| **Rozsah** | Celé řešení, Otevřené dokumenty, Aktuální projekt, Aktuální dokument |
| **Zdroj** | Sestavení + živá analýza, Pouze sestavení, Pouze živá analýza |

Položky sestavení pocházejí z posledního sestavení. Položky živé analýzy pocházejí od jazykové služby během psaní. Chyba, kterou hlásí obě, je uvedena jednou. Ve verzi 6.0 jsem filtr ověřil prostřednictvím automatizace IDE s jednou chybou sestavení, ne výběrem z rozevíracích seznamů.

Do `Tip.cs` jsem vložil chybný řádek:

```csharp
int broken = "text";
```

Editor ho během psaní červeně podtrhne. Po sestavení panel ve verzi 6.0 zobrazil „1 Errors, 0 Warnings, 0 Messages“ a jeden řádek: „Cannot implicitly convert type 'string' to 'int' (CS0029)“ s řádkem a sloupcem. Ve verzi 5.9.8 byla stejná chyba uvedena dvakrát, protože `dotnet build` na konci v souhrnu vypíše každou diagnostiku znovu a IDE četlo oba řádky; 6.0 ji uvádí jednou. První pokus použil v macOS projekt, který cílí na Windows; tam se sestavení brzy zastavilo s upozorněním NETSDK1100 a já jsem do projektu přidal `<EnableWindowsTargeting>true</EnableWindowsTargeting>`, abych se dostal ke kompilátoru.

Panel otevřete pomocí **Zobrazení > Seznam chyb**. Dvojité kliknutí na položku přejde na kód, jako na stránce [Sestavování](building.md#errors-and-output). Ve verzi 6.0 dvojité kliknutí na výše uvedenou chybu otevřelo `Tip.cs` s kurzorem na řádku 7, sloupci 18; první kliknutí řádek jen vybralo. V Seznamu úkolů to fungovalo také, jak je ukázáno níže.

## Seznam úkolů {#task-list}

![Panel Seznam úkolů s TODO a HACK](../../manual/images/task-list.png)

Panel **Seznam úkolů** sbírá komentáře, které začínají značkou. Do `Tip.cs` jsem vložil tyto dva řádky:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panel uvedl oba s řádkem (7 a 8), textem a souborem. Sloupce jsou `!`, **Řádek**, **Popis**, **Soubor** a **Cesta**. Dvojité kliknutí na řádek `TODO` umístilo kurzor v editoru na řádek 7, sloupec 5.

### Značky {#tags}

Nahoře v panelu je pro každou značku jedno tlačítko: `TODO`, `HACK`, `FIXME`, `UNDONE` a `NOTE`. Stisknuté tlačítko zobrazuje komentáře dané značky. Při vypnutém `TODO` seznam ponechal jen položku `HACK`. **Nástroje > Možnosti** má pro samotné značky stránku **Seznam úkolů**; viz [Okno Možnosti](options.md). Tato stránka uvádí pět značek v **Seznamu tokenů** s polem **Název** a tlačítky **Přidat**, **Změnit** a **Odebrat**. Chcete-li přidat vlastní značku, napište ji do pole a stiskněte **Přidat**. Ve verzi 6.0 jsem přidal `MYTAG` a komentář `// MYTAG: three` se v panelu objevil. Přidal jsem ji prostřednictvím automatizace IDE a IDE jsem nerestartoval, abych ověřil, že zůstane.

### Které komentáře se najdou {#which-comments-are-found}

Ve verzi 6.0 jsem tyto komentáře vyzkoušel v souboru C#, v souboru s příponou `.vb`, v souboru s příponou `.txt` a v souboru XAML. Panel byl nastaven na aktuální soubor:

| Komentář | Uveden |
|---|---|
| `// TODO: text` a `//TODO no space` | Ano |
| `int a; // TODO: text` za kódem | Ano |
| `//   TODO: text` s několika mezerami | Ano |
| `// TODO` bez textu | Ano, s textem `TODO` |
| `var u = "http://x"; // TODO: y` | Ano |
| `// todo: text` malými písmeny | Ne |
| `/* TODO: text */` | Ne |
| `/// <summary>TODO: text</summary>` | Ne |
| `// not a TODO: text` se značkou uprostřed | Ne |
| `"TODO: text"` v řetězci | Ne |
| `<!-- TODO: text -->` v XAML | Ne |
| `' TODO: text` a `REM TODO: text` v jazyce Visual Basic | Ano |
| `' HACK: text` v jazyce Visual Basic | Ano |
| `// TODO: text` v souboru `.txt` | Ano |

Značka tedy musí komentář začínat a být velkými písmeny. Ve verzi 5.9.8 se komentáře ve Visual Basic nenacházely a řádek s `//` v řetězci před komentářem se neuváděl; ve verzi 6.0 funguje obojí. Tabulátor před značkou znovu vyzkoušen nebyl.

### Seznam nesleduje každou úpravu {#the-list-does-not-follow-every-edit}

Když jsem do souboru napsal `// TODO: live` a nakonec Enter, položka se objevila hned. Když jsem pak psaní vrátil zpět, položka v seznamu zůstala a její text byl chybný: zobrazovala `TODO: liveusing System.ComponentModel;`, což spojuje starý komentář s řádkem, který po něm následoval. Zmizela, když se soubory znovu prohledaly, což jsem provedl testovacím příkazem. Ve verzi 5.9.8 se soubor znovu prohledal, když jste ho otevřeli, stiskli v něm Enter a v několika dalších případech; neověřil jsem, které další případy ve verzi 6.0 stále platí. Uložení souboru tentokrát vyzkoušeno nebylo. Pokud je položka zastaralá, otevřete soubor znovu. Ve verzi 5.9.8 fungovalo také stisknutí Enter v souboru.

### Rozsah {#scope}

Pole vlevo od tlačítek říká, kde panel hledá. Zobrazovalo **Řešení**. Panel zná tyto rozsahy: řešení, projekt, všechny otevřené soubory, aktuální soubor, obor názvů a aktuální třída. Nastavení rozsahu na aktuální soubor ponechalo obě položky, protože oba komentáře jsou v souboru, který byl otevřený. Nastavil jsem ho testovacím příkazem. Otevření seznamu kliknutím a výběr položky v mém testu rozsah nezměnily, takže nemohu říct, jak se chová s myší.
