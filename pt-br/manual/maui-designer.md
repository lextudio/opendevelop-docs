# Designer do .NET MAUI

O designer do .NET MAUI mostra uma página MAUI como uma imagem que você pode alterar, no macOS, no Windows e no Linux.

> **Novo e em versão prévia.** O suplemento faz parte do lançamento `v6.0.2` do [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) e funciona com o OpenDevelop 6.0.0 e posteriores. Instale-o pelo **Gerenciador de Suplementos**, como [Suplementos extras](extra-addins.md) descreve. Os programas que desenham as páginas são programas separados sob a GPL 3.0; o pacote informa onde está o código-fonte deles.

## Do que você precisa {#what-you-need}

- **macOS:** nada mais.
- **Windows:** o [Windows App Runtime](https://learn.microsoft.com/windows/apps/windows-app-sdk/downloads) 1.8.
- **Linux:** GTK 4.12 ou posterior.

Sem o Windows App Runtime ou o GTK, você pode editar o XAML de uma página, mas ela não é desenhada.

## Criar o design de uma página {#design-a-page}

Abra o arquivo `.xaml` de uma página MAUI e escolha a exibição **Design**.

- Clique em um elemento para selecioná-lo. O painel **Propriedades** e a **Estrutura de Tópicos** acompanham.
- Arraste um elemento da **Caixa de Ferramentas** para a página.
- Arraste um elemento para movê-lo. Arraste uma alça para mudar o tamanho dele. Em um layout de pilha, mover altera a ordem.
- Excluir, recortar, copiar, colar e desfazer funcionam com as teclas e com o menu de contexto.
- Clique duas vezes em um texto para alterá-lo no próprio local.
- A lista acima da imagem tem os tamanhos de um telefone, um tablet e um computador, além dos temas claro e escuro.

Cada alteração é gravada no XAML da página.

## Problemas conhecidos {#known-issues}

- Com a imagem e o XAML lado a lado, o XAML só mostra uma alteração depois que você clica nele. A alteração não é perdida.
- O XAML do MAUI não tem conclusão de código.
- Não há visualizações no emulador do Android nem no simulador do iOS.
- Em duas telas com escalas diferentes, a imagem pode ficar borrada em uma delas.

## O que foi testado {#what-was-tried}

Os desenvolvedores instalaram o suplemento com o Gerenciador de Suplementos no OpenDevelop 6.0.2 no Ubuntu (ARM64). A página foi desenhada com GTK, um botão foi selecionado, o texto dele foi alterado e o arquivo foi salvo. No Windows, eles usaram o mouse para selecionar, mover e redimensionar um botão, e para desfazer, com uma build feita pouco antes do lançamento. No macOS, testaram uma build anterior no OpenDevelop 6.0.1. Eu não testei este suplemento.
