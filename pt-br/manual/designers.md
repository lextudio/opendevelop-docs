# Designers visuais

Um designer mostra uma janela ou um formulário como ele aparece, ao lado do código. O OpenDevelop tem um para arquivos XAML de programas WPF e um para Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro programa WPF](walkthroughs/first-wpf-program.md), [Mostrar dados em uma janela WPF](walkthroughs/wpf-data-and-styles.md), [Seu primeiro programa Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## A exibição de design {#the-design-view}

Quando você abre um arquivo `.xaml`, ou o arquivo principal de um formulário, o editor mostra duas partes: o design acima e o código abaixo. As guias abaixo do design alternam entre as duas exibições. Uma linha acima das guias diz qual designer desenhou a imagem, como "Rendered by OpenAvalon design host".

![A exibição de design de uma janela, com o XAML abaixo](../../manual/images/designer.png)

A barra de ferramentas acima do design tem o zoom da imagem. Escolha **Propriedades** no menu **Exibir** para ver as propriedades do elemento selecionado. **Exibir > Estrutura de Tópicos** mostra os elementos como uma árvore.

### Dar mais espaço a uma parte {#split-bar}

A barra com as guias fica entre o design e o código. Arraste-a para aumentar uma das duas partes. Os botões dela trocam as duas partes, movem a segunda para uma janela própria, as colocam lado a lado ou uma acima da outra e recolhem a segunda. Ainda não testei isso.

### Digitar XAML ao lado do design {#live-design}

O design de uma janela WPF segue o XAML que você digita abaixo dele, cerca de meio segundo depois da última tecla. Uma alteração no design aparece no XAML imediatamente. Um design aberto também mostra os controles alterados depois de uma compilação.

Enquanto o XAML tiver um erro, o último design completo permanece, e a linha de status diz o que está errado. Você não pode alterar nada no design até que o XAML esteja correto novamente. O arquivo mantém o que você digitou.

Ainda não testei isso.

::: warning Atualize a partir da 6.0.0
Na 6.0.0, o texto que você digita depois de clicar na guia **Design** pode faltar no arquivo salvo. A versão 6.0.1 corrige isso. Consulte [Atualizações](installation.md#updates).
:::

## Programas WPF {#wpf-programs}

No Windows, um programa que usa o Microsoft WPF é desenhado pelo host de design da própria Microsoft. No macOS e no Linux, esse host não existe, portanto a exibição de design informa que o projeto usa o Microsoft WPF, que é executado apenas no Windows. Um programa que usa o OpenAvalon é desenhado em todos os sistemas. Consulte [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md) e [Seu primeiro programa OpenAvalon](../ui-framework/first-program.md).

## Programas Windows Forms {#windows-forms-programs}

Um formulário é desenhado pelo host de design do OpenAvalon. As guias são **Design** e **Código-fonte**. Consulte [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md#windows-forms) para um formulário feito para o Windows Forms da Microsoft.

## Editar uma janela ou um formulário {#edit-a-window-or-a-form}

O próprio OpenDevelop é um programa OpenAvalon, e o OpenAvalon é o designer que funciona em todos os sistemas. Esses passos foram testados com uma janela OpenAvalon; as diferenças do Windows Forms vêm em seguida. Os designers do Microsoft WPF e do Microsoft Windows Forms, que existem apenas no Windows, não foram testados.

1. Mostre o painel **Caixa de Ferramentas**. Ele lista os controles que você pode adicionar, nos grupos do Visual Studio: **Controles WPF comuns** e **Todos os controles WPF** para uma janela WPF. Os controles do seu próprio projeto e das referências dele vêm primeiro. Role a lista ou digite na caixa no topo para filtrá-la.
2. Arraste um controle do painel para o design. O designer adiciona um elemento ao XAML e o seleciona. Há [outras maneiras](#place-a-control).
3. Clique em um elemento no design para selecioná-lo, ou escolha-o em **Exibir > Estrutura de Tópicos**. O painel **Propriedades** mostra as propriedades dele. Altere uma, como `Content` de um botão, e o XAML muda junto. Um clique na barra de título da janela desenhada seleciona a própria janela, e um clique ao lado do design não seleciona nada.
4. Pressione o botão de raio no painel Propriedades para listar os eventos do elemento. Clique duas vezes no nome `Click`, e o designer adiciona `Click="Button_Click"` ao XAML e um método `Button_Click` vazio a `MainWindow.xaml.cs`, e abre o método. Para escolher [o nome você mesmo](#event-names), digite-o ao lado do evento e pressione Enter.
5. Salve o arquivo. As alterações estão nos arquivos de código-fonte, portanto você pode lê-las na guia **XAML**.

A partir do OpenDevelop 6.0.2, um lado não ancorado do elemento selecionado mostra em cinza a distância até a borda do contêiner ou da célula do Grid.

![O painel Caixa de Ferramentas ao lado de uma janela OpenAvalon](../../manual/images/designer-tools.png)

Um novo controle tem um tamanho adequado ao tipo dele: um botão tem 75 de largura e 23 de altura, definidos no XAML. Um rótulo ou uma caixa de seleção não tem tamanho definido ali e é tão grande quanto o texto. Testei isso em uma versão de teste da 6.0.0 no macOS, também com uma caixa de texto e uma caixa de listagem, por meio da automação do IDE.

<a id="place-a-control"></a>**Outras formas de adicionar um controle.** Selecione o controle no painel Caixa de Ferramentas e depois clique no design para colocá-lo com o tamanho usual, ou desenhe o retângulo dele com o mouse. Esc desiste da escolha. Um clique duplo ou Enter no painel Caixa de Ferramentas o adiciona ao contêiner selecionado. Tudo isso funciona também para um formulário. Ainda não testei.

**Valores mais fáceis no painel Propriedades.** Isto é para janelas WPF. Testei em uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` e propriedades que também podem estar vazias, como `IsChecked` de uma caixa de seleção, têm uma lista suspensa com os valores conhecidos. Você ainda pode digitar um valor, como `450` para um peso. Antes, `TextDecorations` não podia ser editado.
- `FontFamily` lista as fontes instaladas, cada uma escrita com as próprias letras. As entradas de `TextDecorations` mostram as linhas.
- `RowDefinitions` e `ColumnDefinitions` de um `Grid` mostram os tamanhos como texto, como `40, *, Auto`, e você pode digitar ali. O botão ao lado abre uma linha para cada linha ou coluna, com o número, a unidade e o tamanho atual, e botões para inserir e excluir. Quando você insere ou exclui uma linha ou coluna, os controles nas outras permanecem onde estavam. Um **Desfazer** reverte uma alteração. Quando um tamanho está associado a dados, ou todos os tamanhos estão escritos em um atributo como `RowDefinitions="40,*"`, você só pode alterá-los no XAML. Não testei esses dois casos. Esse editor foi verificado apenas no macOS.

**O menu Editar.** **Recortar**, **Copiar**, **Colar**, **Excluir**, **Desfazer** e **Refazer** também funcionam no design, pelo menu e com as teclas deles. A partir da versão 6.0.1, eles também funcionam logo após um clique na guia **Design** e no painel **Estrutura de Tópicos**. Shift+clique ou Ctrl+clique adiciona um elemento à seleção ou o remove dela.

### Nomear um manipulador de eventos você mesmo {#event-names}

Um nome que você digita ao lado de um evento no painel Propriedades também recebe o método dele.

- Pressione Enter, e o designer adiciona o método. Você continua no painel. Se a classe já tiver um método com esse nome, o designer usa esse.
- Um nome que um método não pode ter, como `class`, é recusado, e o painel mostra o nome antigo novamente.
- Apague o nome para remover o manipulador do elemento. O método permanece no seu código.
- A seta ao lado do nome lista os métodos compatíveis com o evento. Escolha um para usá-lo. Isso funciona em C# e Visual Basic, não em F#. F4 abre a lista pelo teclado.

Em uma janela WPF, um **Desfazer** reverte o nome e o novo método juntos. Testei isso em janelas C#, Visual Basic e [F#](vb-fsharp-desktop.md#events-in-an-f-window) e em um formulário C#. Em C#, também testei o nome de um método que já existia, e a lista em uma janela e em um formulário.

### Mover e redimensionar em uma grade {#raster}

Um elemento de uma janela WPF que você move ou redimensiona se ajusta a uma grade de 8, e a grade aparece no design até você soltar. Se você escolheu outra coisa em uma versão anterior, a sua escolha é mantida.

A barra de ferramentas acima do design tem um botão que desativa o alinhamento, uma lista com outras larguras e um botão que oculta a grade enquanto você arrasta. Outro botão ativa e desativa as guias para outros elementos.

Um formulário inicialmente se alinha a linhas nos outros controles e não mostra grade. Para usar uma grade, escolha **Alinhar à Grade** em **Modo Alinhamento** nas opções de grade em **Ferramentas > Opções > Designer do Windows Forms**. Não testei essa configuração.

Testei mover e redimensionar um botão em uma janela WPF, e redimensionar um em um formulário com as configurações iniciais.

### Definir a fonte em um só lugar {#font-area}

O painel Propriedades tem a família, o tamanho e os estilos da fonte do elemento selecionado juntos em um só lugar. Para um elemento WPF, está na categoria **Texto**, e para um controle Windows Forms, em **Aparência**.

- Escolha uma família na lista ou digite o nome dela.
- Escolha ou digite um tamanho. Um número sozinho está em pixels no WPF. Para um controle Windows Forms, ele mantém a unidade que a fonte tem, inicialmente pontos. Você também pode digitar a unidade, como `18pt` ou `20px`. Janelas WPF armazenam pixels, portanto `18pt` se torna `24`.
- Botões ativam e desativam negrito, itálico e sublinhado. Um controle Windows Forms também tem um para tachado.

Um texto que não é um tamanho não altera nada. Um **Desfazer** reverte uma alteração. Você ainda pode mostrar as propriedades individuais, como `FontWeight`, para valores que os botões não têm. Você vê apenas as propriedades individuais enquanto pesquisa no painel ou o ordena por nome.

Testei isso com um bloco de texto, um botão e um rótulo, em projetos WPF e Windows Forms com OpenAvalon, com uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE. Os desenvolvedores do OpenDevelop testaram no Windows. Não testei a lista de famílias nem vários elementos selecionados juntos.

### Definir tamanho, posição e margens em um só lugar {#layout-area}

As primeiras linhas da categoria **Layout** definem o layout do elemento selecionado, para elementos WPF e controles Windows Forms.

| Linha | WPF | Windows Forms |
|---|---|---|
| Tamanho | Uma caixa para a largura e outra para a altura. Uma caixa vazia significa `Auto` | Uma caixa com a largura e a altura |
| Posição | | `Location`, uma caixa com X e Y |
| Alinhamento | Quatro botões para cada um: `HorizontalAlignment` e `VerticalAlignment`. Clique no ativo para voltar ao padrão | |
| `Margin`, `Padding` | Uma caixa com o valor inteiro: esquerda, superior, direita, inferior | O mesmo |

- Pressione Enter ou saia da linha para definir um valor. Esc restaura o antigo. Os números de uma linha são definidos juntos.
- Para definir os quatro lados de uma vez, digite-os na caixa, como `8,4` para esquerda e direita, depois superior e inferior.
- O botão ao lado de um valor com vários números abre uma caixa para cada lado. Não testei isso.
- O Windows Forms aceita apenas números inteiros aqui. O que não é um número não altera nada.
- A marca no fim de uma linha mostra que o próprio elemento define o valor. Clique nela para voltar ao padrão.
- O botão **...** na primeira linha também mostra as propriedades individuais.

As caixas de uma largura, uma altura ou um tamanho de fonte em uma janela WPF têm setas e aceitam uma palavra ou uma unidade, como `Auto` ou `2in`. Um valor errado recebe uma moldura vermelha com o motivo enquanto você digita. Ainda não testei isso.

`BorderThickness` e `CornerRadius` em uma janela WPF têm a mesma caixa nas próprias linhas. Os cantos seguem no sentido horário a partir do superior esquerdo. Um valor que não são quatro números, como uma associação, é mostrado como texto.

### Escolher cores e pincéis {#brush-area}

Clique na cor de uma propriedade como `Background` ou `BackColor` no painel Propriedades. Um editor se abre abaixo da linha, e cada alteração aparece no design imediatamente. Clique na cor novamente, ou na cruz, para fechá-lo.

Para um elemento WPF, o editor tem estas guias:

- **Sem pincel** remove o pincel.
- **Cor sólida** tem um campo para escolher uma cor e caixas para os números dela.
- **Gradiente** tem uma barra com as cores do gradiente e um pequeno ponteiro abaixo da barra para cada cor. Clique na barra para adicionar uma cor. Arraste o ponteiro dela para movê-la, ou arraste o ponteiro para baixo e solte para remover a cor. Escolha **Linear** ou **Radial** acima da barra. Os botões ao lado invertem o gradiente ou vão para a cor anterior ou a posterior.
- **Imagem** preenche a propriedade com uma figura.
- **Recursos** tem os pincéis dos recursos da janela e as cores do sistema.

Um controle Windows Forms tem apenas **Cor sólida** e **Recursos**. A segunda lista as cores com nome, como `Highlight`.

Em uma caixa, Esc desfaz o que você digitou, e depois de Enter você continua na caixa.

Enquanto você pesquisa no painel, o editor ainda se abre abaixo da linha. Enquanto você ordena o painel por nome, ele se abre em uma janela própria. Nos dois casos, as linhas de layout voltam a ser propriedades individuais.

Um **Desfazer** reverte uma alteração de qualquer um dos editores. Testei as linhas de layout, um design anterior das caixas dos quatro lados, a cor sólida e o gradiente com um botão e uma borda no WPF, e as linhas de layout e uma cor com um botão no Windows Forms. Isso foi em projetos com OpenAvalon, com uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE. Não testei a imagem, o arrasto na barra de gradiente nem vários elementos selecionados juntos.

### Mostrar valores de exemplo em uma janela WPF {#design-data}

O texto que vem de uma associação de dados fica vazio no design, porque o programa não está em execução. O designer mostra os valores que você escreve com o prefixo `d:`. O programa os ignora.

```xml
<Window x:Class="Sample.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:d="http://schemas.microsoft.com/expression/blend/2008"
        xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
        xmlns:local="clr-namespace:Sample"
        mc:Ignorable="d"
        d:DataContext="{d:DesignInstance Type=local:Person, IsDesignTimeCreatable=True}">
  <StackPanel>
    <TextBlock Text="{Binding Name}" />
    <TextBlock d:Text="A sample text" />
    <ListBox d:ItemsSource="{d:SampleData ItemCount=5}" />
  </StackPanel>
</Window>
```

- `d:DataContext` com `d:DesignInstance` fornece um objeto às associações. Com `IsDesignTimeCreatable=True`, o designer cria um `Person` e mostra os valores dele. Sem isso, os textos associados ficam vazios.
- `d:` antes de outra propriedade, como `d:Text`, define o valor dela apenas no design.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` preenche uma lista com itens fictícios. Eles se ajustam às associações do modelo de item ou das colunas.
- Um elemento como `<d:Button>` existe apenas no design.

Um `ListBox`, `ListView` ou `DataGrid` que você arrasta do painel Caixa de Ferramentas recebe dados de exemplo imediatamente. Para desativar isso, desmarque **Mostrar dados de exemplo em novas listas** em **Ferramentas > Opções > Editor de Texto > Editor WPF**.

### Alterar propriedades comuns no elemento {#suggested-actions}

Um elemento selecionado em uma janela WPF tem uma lâmpada ao lado. Clique nela ou pressione Ctrl+. (a tecla de ponto).

- **Propriedades comuns** tem as propriedades que você mais altera, como `Text`, `FontSize` e `Margin`. Para uma lista, `ShowSampleData` ativa e desativa os dados de exemplo.
- **Associação** associa uma propriedade a dados. Escolha a propriedade, digite o caminho, como `Name`, e escolha **Associar**. **Remover** exclui a associação.

Testei os valores de exemplo e a lâmpada em uma janela OpenAvalon, em um build de desenvolvimento no macOS com Apple silicon, por meio da automação do IDE, não com o mouse nem com o teclado.

### Mover um valor para um recurso {#convert-to-resource}

Você pode transformar um valor de um elemento em um recurso da página e depois usá-lo também em outros elementos.

1. Selecione o elemento, por exemplo um botão com um `Background` vermelho.
2. No painel Propriedades, clique com o botão direito no nome da propriedade e escolha **Converter em novo recurso...**.
3. Digite um nome, como `Accent`.

O designer move o valor para os recursos da janela e faz referência a ele:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

O comando só existe quando o próprio elemento define a propriedade, e não para uma associação ou um valor que já é um recurso. O nome precisa ser novo. O recurso vai para o arquivo que você edita, não para `App.xaml`.

### Alterar o modelo de um controle {#copy-template}

Um modelo diz como um controle é desenhado. Você pode começar pelo que o controle tem agora: clique com o botão direito no controle no design e escolha **Editar modelo > Editar uma cópia**. O designer escreve o modelo nos recursos da janela, com os pincéis e estilos que ele usa, e define o `Template` do controle. Depois, altere-o no XAML.

Isso adiciona muitas linhas: um botão recebe nove pincéis e um modelo. Os nomes têm um número, como `ButtonTemplate1`. O designer recusa modelos que vêm de `App.xaml`, de outro arquivo de recursos ou de uma biblioteca de controles.

Um **Desfazer** reverte qualquer um dos comandos. Testei os dois em uma janela OpenAvalon, com uma versão de teste da 6.0.0 no macOS com Apple silicon, por meio da automação do IDE. Os modelos eram os de um botão, uma caixa de seleção, uma caixa de combinação editável e um controle deslizante, e o programa continuou compilando. Não testei o Microsoft WPF nem os casos em que o designer recusa um modelo.

### Windows Forms {#windows-forms}

Os passos são os mesmos com um formulário. Para um formulário, o painel Caixa de Ferramentas tem os grupos que o Visual Studio tem para Windows Forms, como **Controles Comuns** e **Contêineres**. Quando você solta um controle de outro projeto da solução, o designer adiciona a referência de projeto. Não testei isso. Um botão solto se torna um campo `button1` e código que o cria. Um `Text` alterado se torna uma linha `button1.Text = "Clear";`, e um evento se torna uma linha como `button1.Click += ClearClicked;`. Essas linhas estão no arquivo `.Designer.cs` do formulário. No Visual Basic, o método recebe `Handles Button1.Click` em vez de uma linha assim; também não testei isso. Uma alteração afeta apenas as próprias instruções em `InitializeComponent`, e elas estão na ordem que o Visual Studio escreve. Não comparei o resultado com o Visual Studio.

Uma `Font` no painel Propriedades se abre na lista de fontes instaladas, no tamanho e nos estilos, que estão [sempre visíveis](#font-area). Quando um formulário cita uma fonte que não está instalada no seu computador, o designer mantém o nome. Não testei isso.

Você pode editar as propriedades que um `ToolTip` ou um `ErrorProvider` dá aos outros controles. Selecione um controle, e o painel Propriedades as mostra com o nome do componente, por exemplo **ToolTip on toolTip1**. Um texto vazio remove a dica de ferramenta. Testei isso em um botão em um projeto C#, em um build de desenvolvimento no macOS com Apple silicon, por meio da automação do IDE. Os desenvolvedores do OpenDevelop dizem que também funciona em projetos Visual Basic.

**Imagens e textos do projeto.** O designer mostra uma imagem, um texto ou uma configuração que o formulário toma dos recursos ou das configurações do projeto, como `Properties.Resources.logo`. Você não precisa compilar o projeto antes. Para escolher uma imagem, selecione um controle como um `PictureBox` e clique em **...** ao lado de `Image` no painel Propriedades. O menu lista as imagens dos recursos do projeto. **Do arquivo...** coloca outra imagem nos recursos do formulário, e **(nenhum)** remove a imagem. Se o projeto não tiver imagens, o botão abre a caixa de diálogo de arquivo de imediato. Testei uma imagem e um texto em um projeto C#, em uma versão de teste da 6.0.0 no macOS, por meio da automação do IDE. Não testei configurações, **Do arquivo...** nem Visual Basic.

![Um formulário com um novo botão selecionado e suas propriedades](../../manual/images/designer-properties.png)

**Mover, copiar e colar.**

- Solte um controle em qualquer contêiner, como uma célula de um `TableLayoutPanel` ou um painel de um `SplitContainer`, ou arraste-o de um contêiner para outro. O designer marca o local sob o mouse.
- Um controle colado mantém o tamanho, e um contêiner copiado mantém o que há nele. Você também pode colar em outro formulário.
- **Colar** coloca a cópia no contêiner que você selecionou.

**Configurações, formatos e máscaras.** A linha **(ApplicationSettings)** no painel Propriedades associa uma propriedade a uma configuração do projeto. As linhas `FormatString` de uma lista e `Mask` de um `MaskedTextBox` têm um botão que abre uma caixa de diálogo com as escolhas usuais.

**Código que você alterou à mão.** O designer pode alterar ou remover código em `InitializeComponent` que nenhum designer escreve, como `#if` ou um loop. A barra de status dele aponta a primeira linha assim. Mantenha o seu próprio código no construtor, depois da chamada de `InitializeComponent`, ou em outro método.

Testei isso em uma versão de teste da 6.0.0 no macOS com um formulário C#, por meio da automação do IDE: um botão em um `Panel` e uma caixa de seleção em um `FlowLayoutPanel`, um painel copiado com o botão dele em outro contêiner, as duas caixas de diálogo e o aviso de um `#if`. Não testei arrastar com o mouse, os outros contêineres, colar em outro formulário nem **(ApplicationSettings)**.

**Alterações externas.** A partir da versão 6.0.1, quando outro programa altera o formulário, o design mostra a alteração imediatamente. Enquanto o código tiver um erro de sintaxe, a última imagem permanece, esmaecida, e a barra de status indica o arquivo e a linha. O design volta quando o código estiver correto.

### Formulários feitos para .NET Framework {#net-framework-forms}

O .NET usa uma fonte padrão maior do que o .NET Framework. Por isso, um programa mostra um formulário mais antigo maior do que o código dele diz, e o designer também o mostra nesse tamanho. Você vê isso no código: `AutoScaleDimensions` é `6, 13` em vez de `7, 15`.

- Abrir o formulário não altera o arquivo.
- A sua primeira alteração grava os novos tamanhos e posições de todo o formulário, e a barra de status informa isso. Espere um diff grande para cada formulário assim. Um **Desfazer** reverte tudo.
- Estes formulários mantêm os números: formulários localizáveis, formulários derivados de outro formulário, formulários com fonte própria e todos os formulários de um projeto para .NET Framework ou com `ApplicationDefaultFont`.

Isso vem do código do programa e dos testes dele. Não testei no IDE.

### Clicar duas vezes em um controle {#double-click}

Um clique duplo em um controle no design cria o manipulador do evento padrão dele, ou o localiza, e abre o código. Em um formulário, isso também funciona para um componente abaixo do formulário, como o evento `Tick` de um `Timer`.

Em uma janela WPF, um botão recebe `Click`, uma caixa de listagem, `SelectionChanged`. O texto de um `TextBlock`, um `Label`, um `TextBox` e um item de menu, em vez disso, é editado no próprio local. Altere o texto de um botão no painel Propriedades.

Isso vem do código-fonte dos designers. Não testei com o mouse.

### O que foi testado {#what-was-tried}

Nos dois designers, o arrasto e o clique que seleciona foram feitos com entrada real de ponteiro. A alteração de propriedade e o evento foram executados por meio das ações de automação do IDE, não com o mouse no painel Propriedades.

## Se a exibição de design estiver vazia {#if-the-design-view-is-empty}

Compile a solução primeiro. O designer carrega o programa que a compilação gerou, portanto um projeto que nunca foi compilado não tem nada para mostrar.
