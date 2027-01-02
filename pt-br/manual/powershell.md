# PowerShell

O suplemento PowerShell adiciona conclusão de código, verificações, formatação, ajuda, execução e depuração para scripts do PowerShell.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa {#what-you-need}

[PowerShell](https://learn.microsoft.com/powershell/scripting/install/installing-powershell) 7.4.6 ou posterior (`pwsh`). O suplemento inclui o PowerShell Editor Services, que fornece a conclusão de código e as verificações. Se o `pwsh` estiver instalado onde o OpenDevelop não o encontra, escolha-o em **Ferramentas > Opções > PowerShell**.

## Escrever um script {#write-a-script}

Abra um arquivo `.ps1`, `.psm1` ou `.psd1`. Você tem conclusão de código, navegação e os resultados do PSScriptAnalyzer na **Lista de Erros**. O menu de contexto do editor também tem **Show PowerShell Help** e **Expand PowerShell Aliases**.

**Format Document** segue o estilo e as opções em **Ferramentas > Opções > PowerShell**. A mesma página tem os argumentos dos seus scripts e o arquivo de configurações do PSScriptAnalyzer.

## Executar e depurar {#run-and-debug}

- **Depurar > Run PowerShell Script** executa o script no terminal.
- **F8** executa as linhas selecionadas.
- **Depurar > Debug PowerShell Script** o depura. O script é executado em um console do PowerShell no terminal, onde você pode digitar comandos enquanto ele está pausado.

## Testes do Pester {#pester-tests}

Em um arquivo chamado `*.Tests.ps1`, **Run Pester Tests** executa o bloco `Describe`, `Context` ou `It` onde está o cursor, ou o arquivo inteiro. **Debug Pester Tests** faz o mesmo no depurador. Ambos precisam do Pester 5 ou posterior.

## O que foi testado {#what-was-tried}

Os desenvolvedores instalaram o suplemento com o Gerenciador de Suplementos no OpenDevelop 6.0.2 no Ubuntu (ARM64) e viram a conclusão de código em um arquivo `.ps1` com o PowerShell instalado. A depuração e os testes do Pester não foram testados neste lançamento. Eu não testei este suplemento.
