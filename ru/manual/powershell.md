# PowerShell

Плагин PowerShell добавляет автодополнение, проверки, форматирование, справку, запуск и отладку для скриптов PowerShell.

> **Новое, предварительная версия.** Плагин входит в выпуск `v6.0.2` репозитория [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) и работает с OpenDevelop 6.0.0 и новее. Установите его из **Менеджера плагинов**, как описано на странице [Дополнительные плагины](extra-addins.md).

## Что понадобится {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 или новее (`pwsh`). В плагин входит PowerShell Editor Services, который обеспечивает автодополнение и проверки. Если `pwsh` установлен там, где OpenDevelop его не находит, укажите его в **Инструменты > Параметры > PowerShell**.

## Написание скрипта {#write-a-script}

Откройте файл `.ps1`, `.psm1` или `.psd1`. Вы получите автодополнение, навигацию и замечания PSScriptAnalyzer в **Списке ошибок**. В контекстном меню редактора также есть **Show PowerShell Help** и **Expand PowerShell Aliases**.

**Format Document** следует стилю и параметрам из **Инструменты > Параметры > PowerShell**. На той же странице задаются аргументы ваших скриптов и файл настроек PSScriptAnalyzer.

## Запуск и отладка {#run-and-debug}

- **Отладка > Run PowerShell Script** запускает скрипт в терминале.
- **F8** запускает выделенные строки.
- **Отладка > Debug PowerShell Script** отлаживает его. Скрипт выполняется в консоли PowerShell в терминале, где можно вводить команды, пока он приостановлен.

## Тесты Pester {#pester-tests}

В файле с именем `*.Tests.ps1` команда **Run Pester Tests** запускает блок `Describe`, `Context` или `It` в позиции курсора либо весь файл. **Debug Pester Tests** делает то же самое в отладчике. Для обеих нужен Pester 5 или новее.

## Что было проверено {#what-was-tried}

Разработчики установили плагин через Менеджер плагинов в OpenDevelop 6.0.2 в Ubuntu (ARM64) и увидели автодополнение в файле `.ps1` с установленным PowerShell. Отладка и тесты Pester в этом выпуске не проверялись. Я этот плагин не пробовал.
