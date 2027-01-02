# PowerShell

El complemento PowerShell añade finalización de código, comprobaciones, formato, ayuda, ejecución y depuración para scripts de PowerShell.

> **Nuevo y en versión preliminar.** El complemento forma parte de la versión `v6.0.2` de [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) y funciona con OpenDevelop 6.0.0 y posteriores. Instálelo desde el **Administrador de Complementos**, como describe [Complementos adicionales](extra-addins.md).

## Qué necesita {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 o posterior (`pwsh`). El complemento incluye PowerShell Editor Services, que proporciona la finalización de código y las comprobaciones. Si `pwsh` está instalado donde OpenDevelop no lo encuentra, elíjalo en **Herramientas > Opciones > PowerShell**.

## Escribir un script {#write-a-script}

Abra un archivo `.ps1`, `.psm1` o `.psd1`. Obtiene finalización de código, navegación y los resultados de PSScriptAnalyzer en la **Lista de errores**. El menú contextual del editor también tiene **Show PowerShell Help** y **Expand PowerShell Aliases**.

**Format Document** sigue el estilo y las opciones de **Herramientas > Opciones > PowerShell**. La misma página tiene los argumentos de sus scripts y el archivo de configuración de PSScriptAnalyzer.

## Ejecutar y depurar {#run-and-debug}

- **Depurar > Run PowerShell Script** ejecuta el script en el terminal.
- **F8** ejecuta las líneas seleccionadas.
- **Depurar > Debug PowerShell Script** lo depura. El script se ejecuta en una consola de PowerShell en el terminal, donde puede escribir comandos mientras está en pausa.

## Pruebas de Pester {#pester-tests}

En un archivo llamado `*.Tests.ps1`, **Run Pester Tests** ejecuta el bloque `Describe`, `Context` o `It` donde está el cursor, o el archivo completo. **Debug Pester Tests** hace lo mismo en el depurador. Ambos necesitan Pester 5 o posterior.

## Qué se probó {#what-was-tried}

Los desarrolladores instalaron el complemento con el Administrador de Complementos en OpenDevelop 6.0.2 en Ubuntu (ARM64) y vieron la finalización de código en un archivo `.ps1` con PowerShell instalado. La depuración y las pruebas de Pester no se probaron con esta versión. Yo no he probado este complemento.
