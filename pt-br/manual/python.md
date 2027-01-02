# Python

O suplemento Python adiciona conclusão de código, verificações, execução, depuração e testes para arquivos e projetos Python.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve.

## Do que você precisa {#what-you-need}

O suplemento não contém o Python nem suas ferramentas. Instale-os você mesmo:

- **Python.**
- **ty**, para conclusão de código, verificação de tipos e navegação: `uv tool install ty`. Sem ele, um arquivo Python é colorido, e a **Lista de Erros** informa que o ty é necessário.
- **Ruff**, para correções de lint e formatação. Sem ele, o ty funciona sozinho e nada informa que o Ruff está faltando.
- **debugpy**, para depuração, instalado no Python que executa o seu programa: `python -m pip install debugpy`.
- **pytest**, para testes.

O OpenDevelop usa o ambiente virtual (`.venv` ou `venv`) ao lado do seu arquivo ou acima dele e, caso contrário, o `python3` no `PATH`. Escolha outro em **Ferramentas > Opções > Python**.

## Executar e depurar um arquivo {#run-and-debug-a-file}

Abra um arquivo `.py` e escolha **Depurar > Run Python File** para executá-lo no terminal, ou **Depurar > Debug Python File** para depurá-lo com pontos de interrupção, execução passo a passo, **Pilha de chamadas**, **Variáveis Locais** e **Inspeção**. Os dois também estão no menu de contexto do editor.

**Depurar > Attach to debugpy...** conecta-se a um programa que você iniciou com `python -m debugpy --listen 5678 app.py`.

A página **Ferramentas > Opções > Python** contém o interpretador, os argumentos do seu programa, **Just My Code**, para onde vai a saída e se os pacotes de um projeto são instalados quando ele é aberto.

## Projetos {#projects}

A janela Novo projeto tem um modelo **Python Application**. Ele cria um projeto `.pyproj` com um `main.py`. **F5** o depura, e **Ctrl+F5** o executa. No menu **Projeto**, **Create Python Environment** cria um ambiente virtual, e **Select Python Interpreter** escolhe o interpretador do projeto.

## Testes {#tests}

O painel **Testes de unidade** lista os testes pytest de projetos Python e de pastas que têm um arquivo de projeto pytest ou Python. Consulte [Testes de unidade](unit-testing.md).

## O que foi testado {#what-was-tried}

Os desenvolvedores instalaram o suplemento com o Gerenciador de Suplementos no OpenDevelop 6.0.2 no Ubuntu (ARM64). Um arquivo `.py` abriu com cores e, sem o ty, a **Lista de Erros** o pedia. A conclusão de código, a depuração, os testes e o modelo `.pyproj` não foram testados neste lançamento. Eu não testei este suplemento.
