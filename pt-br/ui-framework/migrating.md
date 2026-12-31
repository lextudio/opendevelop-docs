# Migrar um programa WPF ou Windows Forms

Para muitos programas, a migração para o [OpenAvalon](openavalon.md) é uma linha no arquivo de projeto. Esta página a faz no OpenDevelop com dois pequenos exemplos. As imagens são do macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Executar um programa WPF ou Windows Forms em todos os sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Antes de começar {#before-you-start}

- Use o OpenDevelop 6.0.0 ou mais recente.
- Faça commit do seu trabalho, para poder voltar.
- O arquivo de projeto precisa estar no estilo SDK: a primeira linha nomeia um `Sdk`. [Converta um projeto antigo](../manual/projects.md#sdk-style) no Windows primeiro.
- O projeto precisa ter como destino o .NET 10 ou o .NET 11. Se tiver como destino o .NET Framework ou um .NET mais antigo, atualize-o no Windows primeiro e verifique se ainda funciona.
- Procure as partes em [O que exige mais trabalho](#what-needs-more-work).

## WPF {#wpf}

O exemplo é [TipCalculator](../../ui-framework/samples/TipCalculator), uma janela com uma caixa de texto, um controle deslizante e associação de dados.

### 1. Abrir o projeto {#1-open-the-project}

Escolha **Arquivo > Abrir > Projeto/Solução** e selecione `TipCalculator.csproj`. No macOS e no Linux, a exibição de design de `MainWindow.xaml` diz que não pode mostrar um projeto do WPF da Microsoft:

![A exibição de design diz que o projeto usa o Microsoft WPF, que é executado somente no Windows](../../ui-framework/images/wpf-before.png)

**Compilar > Compilar Solução** também falha ali. O painel **Lista de Erros** diz que um projeto que tem como destino o Windows não pode ser compilado neste sistema operacional. No Windows, os dois funcionam.

### 2. Alterar o SDK {#2-change-the-sdk}

Clique com o botão direito no projeto no painel **Projetos** e escolha **Editar Arquivo de Projeto**. Altere a primeira linha e nada mais:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Salve o arquivo. O OpenDevelop carrega o projeto novamente.

![O arquivo de projeto com a nova primeira linha e os erros da última compilação abaixo](../../ui-framework/images/wpf-project-file.png)

A estrutura de destino continua `net10.0-windows`, e `UseWPF` também permanece. O programa ainda é executado em todos os sistemas.

### 3. Compilar e ver a janela {#3-build-and-look-at-the-window}

Escolha **Compilar > Compilar Solução**. A primeira compilação baixa o OpenAvalon. A exibição de design de `MainWindow.xaml` então mostra a janela, e a linha abaixo nomeia o OpenAvalon:

![A exibição de design mostra a janela da calculadora de gorjetas](../../ui-framework/images/wpf-after.png)

### 4. Executá-lo {#4-run-it}

Escolha **Depurar > Executar sem depuração**. Os arquivos XAML e C# continuam os mesmos de antes.

## Windows Forms {#windows-forms}

O exemplo é [Notes](../../ui-framework/samples/Notes), um formulário com uma caixa de texto, um botão e uma lista. Os passos são os mesmos, e é a mesma linha:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` e a estrutura de destino ficam como estão.

Depois da compilação, a exibição de design mostra o formulário:

![A exibição de design mostra o formulário do programa de notas](../../ui-framework/images/winforms-after.png)

## Soluções com vários projetos {#solutions-with-several-projects}

Escreva a versão uma vez, em um arquivo `global.json` na pasta da solução:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Os projetos então usam `Sdk="OpenAvalon.Sdk"` sem uma versão. Se você já tiver um `global.json`, adicione a ele a parte `msbuild-sdks`. Altere todos os projetos que usam WPF ou Windows Forms. Os projetos que não usam nenhum dos dois ficam como estão.

## Se o editor ainda mostrar erros {#if-the-editor-still-shows-errors}

Compile a solução. O editor pode marcar os tipos do novo SDK, e outros nomes, como erros até que uma compilação tenha baixado os pacotes e criado o código que falta.

## O que exige mais trabalho {#what-needs-more-work}

Um programa que compila não está terminado. Estas partes dependem do Windows, portanto examine-as uma a uma:

| O seu programa usa | O que esperar |
|---|---|
| Funções do Windows por `DllImport`, identificadores de janela (`HWND`) ou COM | Não existem no macOS e no Linux. Substitua-os, ou chame-os apenas no Windows. |
| `D3DImage`, Direct3D ou controles nativos dentro de uma janela | Não é portátil. Planeje uma substituição. |
| Impressão em um programa WPF | Usa o CUPS no macOS e no Linux. Teste com os seus próprios documentos. |
| Impressão em um programa Windows Forms | Funciona apenas no Windows. A partir do 12.0.0-preview.225, a visualização de impressão também abre no macOS e no Linux, mas o botão **Imprimir** dela falha ali. |
| `NotifyIcon`, um ícone na área de notificação | O programa é executado no macOS e no Linux, mas nenhum ícone aparece ali. Não faça dele a única forma de abrir ou fechar uma janela. |
| `RenderTargetBitmap`, por exemplo para salvar uma janela como imagem | Funcionou em um pequeno programa no macOS. Teste nos outros sistemas. |
| Leitores de tela e outras ferramentas de acessibilidade | Parcial no Windows e no macOS, e ainda nada no Linux. |
| Bibliotecas de outras empresas | Muitas funcionam sem alteração. Teste cada uma, sobretudo se ela mesma chama o Windows. |
| Caminhos de arquivo | Use `Path.Combine`. Os nomes de arquivo diferenciam maiúsculas de minúsculas na maioria dos sistemas Linux. |

[O que o OpenAvalon fornece](openavalon.md#what-openavalon-provides) tem o estado de cada parte.

Depois teste o programa em todos os sistemas que você deseja suportar.

Se algo funcionar com a versão da Microsoft e não aqui, [abra uma issue](README.md#getting-help) com um pequeno programa que o demonstre.

Testei os dois exemplos em uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE: com o .NET 11, eles compilaram, abriram no designer e iniciaram. Com o .NET 10, compilaram e iniciaram. Isso foi com o 12.0.0-preview.220. Com o 12.0.0-preview.242, apenas os compilei. Não testei o Windows e o Linux.
