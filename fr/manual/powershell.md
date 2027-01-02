# PowerShell

L'AddIn PowerShell ajoute la complétion, les vérifications, la mise en forme, l'aide, l'exécution et le débogage pour les scripts PowerShell.

> **Nouveau et en préversion.** L'AddIn fait partie de la release `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) et fonctionne avec OpenDevelop 6.0.0 et version ultérieure. Installez-le depuis le **Gestionnaire d'AddIns**, comme le décrit [AddIns supplémentaires](extra-addins.md).

## Ce dont vous avez besoin {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 ou version ultérieure (`pwsh`). L'AddIn inclut PowerShell Editor Services, qui fournit la complétion et les vérifications. Si `pwsh` est installé à un endroit où OpenDevelop ne le trouve pas, choisissez-le dans **Outils > Options > PowerShell**.

## Écrire un script {#write-a-script}

Ouvrez un fichier `.ps1`, `.psm1` ou `.psd1`. Vous obtenez la complétion, la navigation et les résultats de PSScriptAnalyzer dans la **Liste d'erreurs**. Le menu contextuel de l'éditeur propose aussi **Show PowerShell Help** et **Expand PowerShell Aliases**.

**Format Document** suit le style et les options de **Outils > Options > PowerShell**. La même page contient les arguments de vos scripts et le fichier de paramètres de PSScriptAnalyzer.

## Exécuter et déboguer {#run-and-debug}

- **Déboguer > Run PowerShell Script** exécute le script dans le terminal.
- **F8** exécute les lignes sélectionnées.
- **Déboguer > Debug PowerShell Script** le débogue. Le script s'exécute dans une console PowerShell du terminal, où vous pouvez taper des commandes pendant qu'il est en pause.

## Tests Pester {#pester-tests}

Dans un fichier nommé `*.Tests.ps1`, **Run Pester Tests** exécute le bloc `Describe`, `Context` ou `It` situé au niveau du point d'insertion, ou le fichier entier. **Debug Pester Tests** fait de même dans le débogueur. Les deux nécessitent Pester 5 ou version ultérieure.

## Ce qui a été essayé {#what-was-tried}

Les développeurs ont installé l'AddIn avec le Gestionnaire d'AddIns dans OpenDevelop 6.0.2 sous Ubuntu (ARM64) et ont vu la complétion dans un fichier `.ps1` avec PowerShell installé. Le débogage et les tests Pester n'ont pas été essayés avec cette release. Je n'ai pas essayé cet AddIn.
