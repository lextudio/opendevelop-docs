# Python

O suplemento Python acrescenta conclusão de código, verificações, execução, depuração e testes para ficheiros e projetos Python.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md).

## O que precisa {#what-you-need}

O suplemento não contém o Python nem as respetivas ferramentas. Instale-os você mesmo:

- **Python.**
- **ty**, para conclusão de código, verificação de tipos e navegação: `uv tool install ty`. Sem ele, um ficheiro Python é colorido, e a **Lista de erros** indica que o ty é necessário.
- **Ruff**, para correções de lint e formatação. Sem ele, o ty funciona sozinho e nada indica que o Ruff está em falta.
- **debugpy**, para depuração, instalado no Python que executa o seu programa: `python -m pip install debugpy`.
- **pytest**, para testes.

O OpenDevelop utiliza o ambiente virtual (`.venv` ou `venv`) ao lado do seu ficheiro ou acima dele e, caso contrário, o `python3` no `PATH`. Escolha outro em **Ferramentas > Opções > Python**.

## Executar e depurar um ficheiro {#run-and-debug-a-file}

Abra um ficheiro `.py` e escolha **Depurar > Run Python File** para o executar no terminal, ou **Depurar > Debug Python File** para o depurar com pontos de interrupção, execução passo a passo, **Pilha de chamadas**, **Variáveis locais** e **Inspeção**. Ambos estão também no menu de contexto do editor.

**Depurar > Attach to debugpy...** liga-se a um programa que iniciou com `python -m debugpy --listen 5678 app.py`.

A página **Ferramentas > Opções > Python** contém o interpretador, os argumentos do seu programa, **Just My Code**, para onde vai a saída e se os pacotes de um projeto são instalados quando este é aberto.

## Projetos {#projects}

A janela Novo projeto tem um modelo **Python Application**. Cria um projeto `.pyproj` com um `main.py`. **F5** depura-o e **Ctrl+F5** executa-o. No menu **Projeto**, **Create Python Environment** cria um ambiente virtual e **Select Python Interpreter** escolhe o interpretador do projeto.

## Testes {#tests}

O painel **Testes de unidade** lista os testes pytest de projetos Python e de pastas que têm um ficheiro de projeto pytest ou Python. Consulte [Testes de unidade](unit-testing.md).

## O que foi experimentado {#what-was-tried}

Os programadores instalaram o suplemento com o Gestor de suplementos no OpenDevelop 6.0.2 em Ubuntu (ARM64). Um ficheiro `.py` abriu com cores e, sem o ty, a **Lista de erros** pedia-o. A conclusão de código, a depuração, os testes e o modelo `.pyproj` não foram experimentados com esta versão. Eu não experimentei este suplemento.
