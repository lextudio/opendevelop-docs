# Designer .NET MAUI

O designer .NET MAUI mostra uma página MAUI como uma imagem que pode alterar, em macOS, Windows e Linux.

> **Novo e em pré-visualização.** O suplemento faz parte da versão `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o a partir do **Gestor de suplementos**, como descreve [Suplementos adicionais](extra-addins.md). Os programas que desenham as páginas são programas separados sob a GPL 3.0; o pacote indica onde está o respetivo código-fonte.

## O que precisa {#what-you-need}

- **macOS:** nada mais.
- **Windows:** o [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 ou posterior.

Sem o Windows App Runtime ou o GTK pode editar o XAML de uma página, mas ela não é desenhada.

## Desenhar uma página {#design-a-page}

Abra o ficheiro `.xaml` de uma página MAUI e escolha a vista **Design**.

- Clique num elemento para o selecionar. O painel **Propriedades** e a **Estrutura** acompanham.
- Arraste um elemento da **Caixa de ferramentas** para a página.
- Arraste um elemento para o mover. Arraste uma alça para alterar o tamanho. Num esquema em pilha, mover altera a ordem.
- Eliminar, cortar, copiar, colar e anular funcionam com as teclas e com o menu de contexto.
- Faça duplo clique num texto para o alterar no local.
- A lista por cima da imagem tem os tamanhos de um telefone, um tablet e um computador, e os temas claro e escuro.

Cada alteração é escrita no XAML da página.

## Problemas conhecidos {#known-issues}

- Com a imagem e o XAML lado a lado, o XAML só mostra uma alteração depois de clicar nele. A alteração não se perde.
- O XAML do MAUI não tem conclusão de código.
- Não estão incluídas pré-visualizações no emulador Android nem no simulador iOS.
- Em dois ecrãs com escalas diferentes, a imagem pode ficar esbatida num deles.

## O que foi experimentado {#what-was-tried}

Os programadores instalaram o suplemento com o Gestor de suplementos no OpenDevelop 6.0.2 em Ubuntu (ARM64). A página foi desenhada com GTK, um botão foi selecionado, o respetivo texto alterado e o ficheiro guardado. No Windows, usaram o rato para selecionar, mover e redimensionar um botão, e para anular, com uma compilação de pouco antes da versão. Em macOS, experimentaram uma compilação anterior no OpenDevelop 6.0.1. Eu não experimentei este suplemento.
