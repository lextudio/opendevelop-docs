# OpenDecompile {#opendecompile}

O OpenDecompile abre assemblagens .NET e mostra-as como C#. É o suplemento de descompilador do OpenDevelop por si só, sem o IDE. Leia primeiro [Ferramentas autónomas](README.md) para saber em que estado está: foi compilado e experimentado apenas em macOS com Apple silicon, e ainda não há nada para transferir. O ícone vem do [Project Roma](https://github.com/lextudio/project-roma), que tem licença MIT.

## O que pode fazer {#what-you-can-do}

- Abrir uma assemblagem e percorrê-la no painel **Assemblagens**.
- Pesquisá-la no painel **Procurar** e descobrir onde algo é utilizado no painel **Analisar**.
- Ler o código descompilado no editor.
- Utilizar os menus **Ficheiro**, **Ver** e **Janela** do descompilador.
- Escolher a língua da interface. Segue o sistema, como no IDE, e tem as mesmas línguas.

Funciona como o ILSpy: as assemblagens são uma árvore num painel próprio. No IDE são antes projetos, mas as funções são as mesmas. [Utilizar o OpenDevelop como substituto do ILSpy](../manual/ilspy.md) descreve-as.

## O que não tem {#what-it-does-not-have}

Não há projetos, compilações nem depurador. O editor de texto está lá apenas para mostrar código.

## Não experimentado {#not-tried}

- Windows e Linux.
- Tudo o que [essa página](../manual/ilspy.md#not-tried) indica como não experimentado.
