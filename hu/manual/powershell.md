# PowerShell

A PowerShell kiegészítő kiegészítést, ellenőrzéseket, formázást, súgót, futtatást és hibakeresést ad a PowerShell-parancsfájlokhoz.

> **Új és előzetes.** A kiegészítő az [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) `v6.0.2` kiadásának része, és az OpenDevelop 6.0.0-s és újabb verzióival működik. Telepítse a **Kiegészítőkezelőből**, az [Extra kiegészítők](extra-addins.md) leírása szerint.

## Amire szüksége van {#what-you-need}

A [PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6-os vagy újabb verziója (`pwsh`). A kiegészítő tartalmazza a PowerShell Editor Servicest, amely a kiegészítést és az ellenőrzéseket biztosítja. Ha a `pwsh` olyan helyre van telepítve, ahol az OpenDevelop nem találja, válassza ki az **Eszközök > Beállítások > PowerShell** oldalon.

## Parancsfájl írása {#write-a-script}

Nyisson meg egy `.ps1`, `.psm1` vagy `.psd1` fájlt. Kiegészítést, navigációt és a PSScriptAnalyzer megállapításait kapja a **Hibalistában**. A szerkesztő helyi menüjében a **Show PowerShell Help** és az **Expand PowerShell Aliases** parancs is megtalálható.

A **Format Document** az **Eszközök > Beállítások > PowerShell** oldalon megadott stílust és beállításokat követi. Ugyanezen az oldalon találhatók a parancsfájlok argumentumai és a PSScriptAnalyzer beállításfájlja.

## Futtatás és hibakeresés {#run-and-debug}

- A **Hibakeresés > Run PowerShell Script** a terminálban futtatja a parancsfájlt.
- Az **F8** a kijelölt sorokat futtatja.
- A **Hibakeresés > Debug PowerShell Script** hibakereséssel futtatja. A parancsfájl a terminálban lévő PowerShell-konzolban fut, ahol szüneteltetés közben parancsokat írhat be.

## Pester-tesztek {#pester-tests}

Egy `*.Tests.ps1` nevű fájlban a **Run Pester Tests** a kurzornál lévő `Describe`, `Context` vagy `It` blokkot, illetve az egész fájlt futtatja. A **Debug Pester Tests** ugyanezt a hibakeresőben teszi. Mindkettőhöz Pester 5-ös vagy újabb szükséges.

## Amit kipróbáltak {#what-was-tried}

A fejlesztők Ubuntun (ARM64) a Kiegészítőkezelővel telepítették a kiegészítőt az OpenDevelop 6.0.2-be, és telepített PowerShell mellett látták a kiegészítést egy `.ps1` fájlban. A hibakeresést és a Pester-teszteket ezzel a kiadással nem próbálták ki. Ezt a kiegészítőt én nem próbáltam ki.
