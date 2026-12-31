# Sestavování

## Příkazy pro sestavení {#build-commands}

| Chcete-li | Příkaz | Zkratka |
|---|---|---|
| Zkompilovat, co se změnilo | **Sestavení > Sestavit řešení** | Ctrl+Shift+B (v macOS Cmd+Shift+B) |
| Zkompilovat všechno znovu | **Sestavení > Znovu sestavit řešení** | Alt+F8 (v macOS Option+F8) |
| Smazat výstup sestavení | **Sestavení > Vyčistit řešení** | |
| Zastavit běžící sestavení | **Sestavení > Přerušit sestavení** | |

**Přerušit sestavení** ukončí `dotnet build` a všechno, co spustil. Tento příkaz jsem pro tuto stránku nezkoušel.

Když je vybraný projekt, má nabídka **Sestavení** i příkazy jen pro tento projekt: Ctrl+B (v macOS Cmd+B) ho sestaví a Alt+F9 (v macOS Option+F9) ho znovu sestaví.

Sestavení používá MSBuild ze sady .NET SDK vybrané v části **Nástroje > Možnosti > Obecné > .NET SDK**. Pokud projekt cílí na verzi .NET, kterou tato sada SDK nepodporuje, vyberte jinou. Ve Windows můžete místo toho sestavovat nástrojem MSBuild z Visual Studia, viz [Build Tools ve Windows](installation.md#build-tools).

## Konfigurace {#configurations}

Řešení má obvykle konfiguraci Debug, která je nejlepší pro hledání chyb, a konfiguraci Release, která je optimalizovaná. Konfiguraci zvolte v **Sestavení > Zvolit konfiguraci** a platformu v **Sestavení > Zvolit platformu**. Chcete-li je přidat nebo změnit, zvolte **Sestavení > Upravit konfigurace/platformy**.

## Chyby a výstup {#errors-and-output}

Panel **Seznam chyb** uvádí chyby, upozornění a zprávy. Dvojím kliknutím na položku přejdete na kód. Panel **Výstup** obsahuje celý text sestavení; pokud zobrazuje něco jiného, zvolte kategorii **Sestavení**. Pokud panel není vidět, otevřete ho pomocí **Zobrazení > Seznam chyb** nebo **Zobrazení > Výstup**.

![Panel Seznam chyb zobrazuje chybu v Program.cs](../../manual/images/error-list.png)

## Balíčky {#packages}

**Projekt > Spravovat balíčky** vyhledává, instaluje, aktualizuje a odebírá balíčky NuGet. Ukazuje také, které balíčky jsou zastaralé nebo mají známá ohrožení zabezpečení. **Projekt > Obnovit balíčky** stáhne balíčky, na které projekt už odkazuje; sestavení to v případě potřeby dělá také.

Odkud balíčky pocházejí, se nastavuje v části **Nástroje > Možnosti > Správa balíčků > Zdroje balíčků**. Postup najdete na stránce [Balíčky NuGet](packages.md).

## Možnosti sestavení {#build-options}

**Nástroje > Možnosti > Obecné > Projekty a řešení** nastavuje

- kolik projektů se sestavuje současně;
- jak podrobně sestavení zapisuje do panelu **Výstup**;
- co se sestaví před spuštěním programu;
- zda se sestavení zastaví po prvním projektu, který selže.

Řešení může obsahovat projekty, které OpenDevelop nedokázal načíst. Konec výstupu sestavení je jmenuje, protože sestaveny nebyly.

### Možnosti projektu {#project-options}

Možnosti jednoho projektu jsou v **Projekt > Možnosti projektu**. Dvě z jeho stránek:

- **Kompilace** pro C# a F#: možnosti kompilátoru, například podmíněné symboly a optimalizace. U F# také koncová volání, verze jazyka, odkazové typy s možnou hodnotou null a další příznaky.
- **Informace o sestavení** pro C#: název, společnost, autorská práva, verze a další údaje souboru programu. Pokud projekt tyto hodnoty uchovává ve zdrojovém kódu, stránka to uvede a nic nezmění.

Všechny stránky zobrazují hodnoty, které sestavení skutečně používá, i ty z `Directory.Build.props`. Při ukládání se zapíše jen to, co jste změnili. Tyto stránky jsem ještě nezkoušel.

## Když se sestavení nespustí {#if-a-build-does-not-start}

Řešení v Omezeném režimu nelze sestavit. Chcete-li důvěřovat jeho složce, zvolte **Nástroje > Důvěryhodnost pracovního prostoru**.
