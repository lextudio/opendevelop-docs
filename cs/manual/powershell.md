# PowerShell

Doplněk PowerShell přidává doplňování, kontroly, formátování, nápovědu, spouštění a ladění skriptů PowerShellu.

> **Novinka ve verzi Preview.** Doplněk je součástí vydání `v6.0.2` repozitáře [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) a funguje s OpenDevelopem 6.0.0 a novějším. Nainstalujte ho ze **Správce doplňků**, jak popisuje stránka [Další doplňky](extra-addins.md).

## Co potřebujete {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 nebo novější (`pwsh`). Doplněk obsahuje PowerShell Editor Services, které zajišťují doplňování a kontroly. Pokud je `pwsh` nainstalován tam, kde ho OpenDevelop nenajde, vyberte ho v **Nástroje > Možnosti > PowerShell**.

## Napište skript {#write-a-script}

Otevřete soubor `.ps1`, `.psm1` nebo `.psd1`. Získáte doplňování, navigaci a nálezy PSScriptAnalyzer v **Seznamu chyb**. Kontextová nabídka editoru obsahuje také **Show PowerShell Help** a **Expand PowerShell Aliases**.

**Format Document** se řídí stylem a volbami v **Nástroje > Možnosti > PowerShell**. Na téže stránce jsou argumenty vašich skriptů a soubor nastavení PSScriptAnalyzer.

## Spuštění a ladění {#run-and-debug}

- **Ladění > Run PowerShell Script** spustí skript v terminálu.
- **F8** spustí vybrané řádky.
- **Ladění > Debug PowerShell Script** ho ladí. Skript běží v konzole PowerShellu v terminálu, kde můžete při pozastavení zadávat příkazy.

## Testy Pester {#pester-tests}

V souboru s názvem `*.Tests.ps1` spustí **Run Pester Tests** blok `Describe`, `Context` nebo `It` na pozici kurzoru, případně celý soubor. **Debug Pester Tests** udělá totéž v ladicím programu. Obojí vyžaduje Pester 5 nebo novější.

## Co bylo vyzkoušeno {#what-was-tried}

Vývojáři nainstalovali doplněk Správcem doplňků do OpenDevelopu 6.0.2 v Ubuntu (ARM64) a s nainstalovaným PowerShellem viděli doplňování v souboru `.ps1`. Ladění a testy Pester nebyly s tímto vydáním vyzkoušeny. Tento doplněk jsem nezkoušel.
