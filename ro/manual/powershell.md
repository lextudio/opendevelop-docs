# PowerShell

Suplimentul PowerShell adaugă completare, verificări, formatare, ajutor, rulare și depanare pentru scripturile PowerShell.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## De ce aveți nevoie {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 sau mai nou (`pwsh`). Suplimentul include PowerShell Editor Services, care oferă completarea și verificările. Dacă `pwsh` este instalat într-un loc unde OpenDevelop nu îl găsește, alegeți-l în **Instrumente > Opțiuni > PowerShell**.

## Scrieți un script {#write-a-script}

Deschideți un fișier `.ps1`, `.psm1` sau `.psd1`. Primiți completare, navigare și constatările PSScriptAnalyzer în **Lista erorilor**. Meniul de clic dreapta al editorului are și **Show PowerShell Help** și **Expand PowerShell Aliases**.

**Format Document** respectă stilul și opțiunile din **Instrumente > Opțiuni > PowerShell**. Aceeași pagină are argumentele scripturilor dumneavoastră și fișierul de setări PSScriptAnalyzer.

## Rulați și depanați {#run-and-debug}

- **Depanare > Run PowerShell Script** rulează scriptul în terminal.
- **F8** rulează liniile selectate.
- **Depanare > Debug PowerShell Script** îl depanează. Scriptul rulează într-o consolă PowerShell din terminal, unde puteți tasta comenzi cât timp este întrerupt.

## Teste Pester {#pester-tests}

Într-un fișier numit `*.Tests.ps1`, **Run Pester Tests** rulează blocul `Describe`, `Context` sau `It` de la cursor ori întregul fișier. **Debug Pester Tests** face același lucru în depanator. Ambele necesită Pester 5 sau mai nou.

## Ce s-a încercat {#what-was-tried}

Dezvoltatorii au instalat suplimentul cu Managerul de suplimente în OpenDevelop 6.0.2 pe Ubuntu (ARM64) și au văzut completarea într-un fișier `.ps1` cu PowerShell instalat. Depanarea și testele Pester nu au fost încercate cu această lansare. Eu nu am încercat acest supliment.
