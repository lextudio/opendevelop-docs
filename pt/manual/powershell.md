# PowerShell

O suplemento PowerShell acrescenta conclusão de código, verificações, formatação, ajuda, execução e depuração para scripts PowerShell.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 ou posterior (`pwsh`). O suplemento inclui o PowerShell Editor Services, que fornece a conclusão de código e as verificações. Se o `pwsh` estiver instalado onde o OpenDevelop não o encontra, escolha-o em **Ferramentas > Opções > PowerShell**.

## Escrever um script {#write-a-script}

Abra um ficheiro `.ps1`, `.psm1` ou `.psd1`. Obtém conclusão de código, navegação e os resultados do PSScriptAnalyzer na **Lista de erros**. O menu de contexto do editor também tem **Show PowerShell Help** e **Expand PowerShell Aliases**.

**Format Document** segue o estilo e as opções em **Ferramentas > Opções > PowerShell**. A mesma página tem os argumentos dos seus scripts e o ficheiro de definições do PSScriptAnalyzer.

## Executar e depurar {#run-and-debug}

- **Depurar > Run PowerShell Script** executa o script no terminal.
- **F8** executa as linhas selecionadas.
- **Depurar > Debug PowerShell Script** depura-o. O script é executado numa consola do PowerShell no terminal, onde pode escrever comandos enquanto está em pausa.

## Testes Pester {#pester-tests}

Num ficheiro com o nome `*.Tests.ps1`, **Run Pester Tests** executa o bloco `Describe`, `Context` ou `It` onde está o cursor, ou o ficheiro inteiro. **Debug Pester Tests** faz o mesmo no depurador. Ambos precisam do Pester 5 ou posterior.

## O que foi experimentado {#what-was-tried}

Os programadores instalaram o suplemento com o Gestor de suplementos no OpenDevelop 6.0.2 em Ubuntu (ARM64) e viram a conclusão de código num ficheiro `.ps1` com o PowerShell instalado. A depuração e os testes Pester não foram experimentados com esta versão. Eu não experimentei este suplemento.
