# Migrar um programa WPF ou Windows Forms

Para muitos programas, a migração para o [OpenAvalon](openavalon.md) é uma linha no ficheiro de projeto. Esta página faz isso no OpenDevelop com dois pequenos exemplos. As imagens são de macOS.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Executar um programa WPF ou Windows Forms em todos os sistemas](../manual/walkthroughs/move-to-openavalon.md).
<!-- /walkthroughs -->

## Antes de começar {#before-you-start}

- Utilize o OpenDevelop 6.0.0 ou mais recente.
- Faça commit do seu trabalho, para poder voltar atrás.
- O ficheiro de projeto tem de estar no estilo SDK: a primeira linha indica um `Sdk`. [Converta primeiro um projeto antigo](../manual/projects.md#sdk-style) em Windows.
- O projeto tem de ter como destino o .NET 10 ou o .NET 11. Se tiver como destino o .NET Framework ou um .NET mais antigo, atualize-o primeiro em Windows e verifique que continua a funcionar.
- Procure as partes em [O que precisa de mais trabalho](#what-needs-more-work).

## WPF {#wpf}

O exemplo é [TipCalculator](../../ui-framework/samples/TipCalculator), uma janela com uma caixa de texto, um controlo de deslize e ligação de dados.

### 1. Abrir o projeto {#1-open-the-project}

Escolha **Ficheiro > Abrir > Projeto/Solução** e selecione `TipCalculator.csproj`. Em macOS e Linux, a vista de design de `MainWindow.xaml` diz que não consegue mostrar um projeto para o WPF da Microsoft:

![A vista de design diz que o projeto utiliza o Microsoft WPF, que só funciona em Windows](../../ui-framework/images/wpf-before.png)

**Compilar > Compilar solução** também falha aí. O painel **Lista de erros** diz que um projeto com destino Windows não pode ser compilado neste sistema operativo. Em Windows, ambos funcionam.

### 2. Alterar o SDK {#2-change-the-sdk}

Clique com o botão direito no projeto no painel **Projetos** e escolha **Editar ficheiro de projeto**. Altere a primeira linha e mais nada:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

Guarde o ficheiro. O OpenDevelop carrega novamente o projeto.

![O ficheiro de projeto com a nova primeira linha e, abaixo, os erros da última compilação](../../ui-framework/images/wpf-project-file.png)

A framework de destino continua `net10.0-windows`, e `UseWPF` também permanece. O programa continua a funcionar em todos os sistemas.

### 3. Compilar e ver a janela {#3-build-and-look-at-the-window}

Escolha **Compilar > Compilar solução**. A primeira compilação transfere o OpenAvalon. A vista de design de `MainWindow.xaml` mostra então a janela, e a linha abaixo dela indica o OpenAvalon:

![A vista de design mostra a janela da calculadora de gorjetas](../../ui-framework/images/wpf-after.png)

### 4. Executá-lo {#4-run-it}

Escolha **Depurar > Executar sem depurador**. Os ficheiros XAML e C# continuam a ser os mesmos de antes.

## Windows Forms {#windows-forms}

O exemplo é [Notes](../../ui-framework/samples/Notes), um formulário com uma caixa de texto, um botão e uma lista. Os passos são os mesmos, e é a mesma linha:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

`UseWindowsForms` e a framework de destino ficam como estão.

Após a compilação, a vista de design mostra o formulário:

![A vista de design mostra o formulário do programa de notas](../../ui-framework/images/winforms-after.png)

## Soluções com vários projetos {#solutions-with-several-projects}

Escreva a versão uma vez, num ficheiro `global.json` na pasta da solução:

```json
{
  "msbuild-sdks": {
    "OpenAvalon.Sdk": "12.0.0-preview.242"
  }
}
```

Os projetos utilizam então `Sdk="OpenAvalon.Sdk"` sem uma versão. Se já tiver um `global.json`, acrescente-lhe a parte `msbuild-sdks`. Altere todos os projetos que utilizem WPF ou Windows Forms. Os projetos que não utilizem nenhum ficam como estão.

## Se o editor ainda mostrar erros {#if-the-editor-still-shows-errors}

Compile a solução. O editor pode assinalar os tipos do novo SDK, e outros nomes, como erros até que uma compilação tenha transferido os pacotes e criado o código em falta.

## O que precisa de mais trabalho {#what-needs-more-work}

Um programa que compila não está terminado. Estas partes dependem do Windows, por isso examine-as uma a uma:

| O seu programa utiliza | O que esperar |
|---|---|
| Funções do Windows através de `DllImport`, identificadores de janela (`HWND`) ou COM | Não existem em macOS e Linux. Substitua-as, ou chame-as apenas em Windows. |
| `D3DImage`, Direct3D ou controlos nativos dentro de uma janela | Não é portável. Planeie uma substituição. |
| Impressão num programa WPF | Utiliza CUPS em macOS e Linux. Teste-a com os seus próprios documentos. |
| Impressão num programa Windows Forms | Funciona apenas em Windows. A partir da 12.0.0-preview.225, a pré-visualização de impressão também se abre em macOS e Linux, mas o botão **Imprimir** falha aí. |
| `NotifyIcon`, um ícone na área de notificação | O programa funciona em macOS e Linux, mas nenhum ícone aparece aí. Não faça dele a única forma de abrir ou fechar uma janela. |
| `RenderTargetBitmap`, por exemplo para guardar uma janela como imagem | Funcionou num pequeno programa em macOS. Teste-o nos outros sistemas. |
| Leitores de ecrã e outras ferramentas de acessibilidade | Parcial em Windows e macOS, e ainda nada em Linux. |
| Bibliotecas de outras empresas | Muitas funcionam sem alterações. Teste cada uma, sobretudo se ela própria chamar o Windows. |
| Caminhos de ficheiros | Utilize `Path.Combine`. Os nomes de ficheiro são sensíveis a maiúsculas e minúsculas na maioria dos sistemas Linux. |

[O que o OpenAvalon fornece](openavalon.md#what-openavalon-provides) tem o estado de cada parte.

Depois teste o programa em todos os sistemas que pretenda suportar.

Se algo funcionar com a versão da Microsoft e não aqui, [abra um issue](README.md#getting-help) com um pequeno programa que o demonstre.

Experimentei ambos os exemplos numa versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE: com o .NET 11 compilaram, abriram-se no designer e arrancaram. Com o .NET 10 compilaram e arrancaram. Isso foi com a 12.0.0-preview.220. Com a 12.0.0-preview.242 apenas os compilei. Não experimentei o Windows nem o Linux.
