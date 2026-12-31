# OpenDecompile {#opendecompile}

O OpenDecompile abre assemblies .NET e os mostra como C#. É o suplemento de descompilador do OpenDevelop separado, sem o IDE. Leia primeiro [Ferramentas independentes](README.md) para saber em que estado ele está: foi compilado e testado apenas no macOS com Apple silicon, e ainda não há nada para baixar. O ícone vem do [Project Roma](https://github.com/lextudio/project-roma), que tem licença MIT.

## O que você pode fazer {#what-you-can-do}

- Abrir um assembly e percorrê-lo no painel **Assemblies**.
- Pesquisar nele no painel **Pesquisar** e descobrir onde algo é usado no painel **Analisar**.
- Ler o código descompilado no editor.
- Usar os menus **Arquivo**, **Exibir** e **Janelas** do descompilador.
- Escolher o idioma da interface. Ele segue o sistema, como no IDE, e tem os mesmos idiomas.

Ele funciona como o ILSpy: os assemblies são uma árvore em um painel próprio. No IDE, eles são projetos, mas as funções são as mesmas. [Usar o OpenDevelop no lugar do ILSpy](../manual/ilspy.md) as descreve.

## O que ele não tem {#what-it-does-not-have}

Não há projetos, compilações nem depurador. O editor de texto existe apenas para mostrar código.

## Não testado {#not-tried}

- Windows e Linux.
- Tudo o que [aquela página](../manual/ilspy.md#not-tried) lista como não testado.
