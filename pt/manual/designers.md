# Designers visuais

Um designer mostra uma janela ou um formulário tal como se apresenta, junto ao respetivo código. O OpenDevelop tem um para os ficheiros XAML de programas WPF e outro para Windows Forms.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [O seu primeiro programa WPF](walkthroughs/first-wpf-program.md), [Mostrar dados numa janela WPF](walkthroughs/wpf-data-and-styles.md), [O seu primeiro programa Windows Forms](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## A vista de design {#the-design-view}

Quando abre um ficheiro `.xaml`, ou o ficheiro principal de um formulário, o editor mostra duas partes: o design em cima e o código em baixo. Os separadores por baixo do design alternam entre as duas vistas. Uma linha por cima dos separadores diz qual o designer que desenhou a imagem, como "Renderizado pelo host de design OpenAvalon".

![A vista de design de uma janela, com o XAML em baixo](../../manual/images/designer.png)

A barra de ferramentas por cima do design tem o zoom da imagem. Escolha **Propriedades** no menu **Ver** para ver as propriedades do elemento selecionado. **Ver > Estrutura** mostra os elementos em árvore.

### Dar mais espaço a uma parte {#split-bar}

A barra com os separadores está entre o design e o código. Arraste-a para aumentar uma das duas partes. Os respetivos botões trocam as duas partes, movem a segunda para uma janela própria, colocam-nas lado a lado ou uma sobre a outra, e recolhem a segunda. Ainda não experimentei isto.

### Escrever XAML junto ao design {#live-design}

O design de uma janela WPF acompanha o XAML que escreve por baixo, cerca de meio segundo após a última tecla. Uma alteração no design aparece de imediato no XAML. Um design aberto também mostra controlos alterados após uma compilação.

Enquanto o XAML tiver um erro, mantém-se o último design completo, e a linha de estado diz o que está mal. Não pode alterar nada no design até o XAML voltar a estar correto. O ficheiro mantém o que escreveu.

Ainda não experimentei isto.

::: warning Atualizar a partir da 6.0.0
Na 6.0.0, o texto que escreve após clicar no separador **Design** pode não constar do ficheiro guardado. A versão 6.0.1 corrige isto. Consulte [Atualizações](installation.md#updates).
:::

## Programas WPF {#wpf-programs}

Em Windows, um programa que utilize o Microsoft WPF é desenhado pelo host de design da própria Microsoft. Em macOS e Linux esse host não existe, pelo que a vista de design diz que o projeto utiliza o Microsoft WPF, que só funciona em Windows. Um programa que utilize o OpenAvalon é desenhado em todos os sistemas. Consulte [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md) e [O seu primeiro programa OpenAvalon](../ui-framework/first-program.md).

## Programas Windows Forms {#windows-forms-programs}

Um formulário é desenhado pelo host de design do OpenAvalon. Os separadores são **Design** e **Código-fonte**. Consulte [Migrar um programa WPF ou Windows Forms](../ui-framework/migrating.md#windows-forms) para um formulário feito para o Windows Forms da Microsoft.

## Editar uma janela ou um formulário {#edit-a-window-or-a-form}

O próprio OpenDevelop é um programa OpenAvalon, e o OpenAvalon é o designer que funciona em todos os sistemas. Estes passos foram experimentados com uma janela OpenAvalon; seguem-se as diferenças do Windows Forms. Os designers do Microsoft WPF e do Microsoft Windows Forms, que só existem em Windows, não foram experimentados.

1. Mostre o painel **Caixa de ferramentas**. Apresenta os controlos que pode adicionar, nos grupos do Visual Studio: **Controlos WPF comuns** e **Todos os controlos WPF** para uma janela WPF. Os controlos do seu próprio projeto e das respetivas referências aparecem primeiro. Percorra a lista, ou escreva na caixa no topo para a filtrar.
2. Arraste um controlo do painel para o design. O designer adiciona um elemento ao XAML e seleciona-o. Há [outras formas](#place-a-control).
3. Clique num elemento no design para o selecionar, ou escolha-o em **Ver > Estrutura**. O painel **Propriedades** mostra as respetivas propriedades. Altere uma, como o `Content` de um botão, e o XAML muda com ela. Um clique na barra de título da janela desenhada seleciona a própria janela, e um clique fora do design não seleciona nada.
4. Prima o botão com o raio no painel Propriedades para apresentar os eventos do elemento. Faça duplo clique no nome `Click` e o designer adiciona `Click="Button_Click"` ao XAML e um método `Button_Click` vazio a `MainWindow.xaml.cs`, e abre o método. Para escolher [o nome você mesmo](#event-names), escreva-o junto ao evento e prima Enter.
5. Guarde o ficheiro. As alterações estão nos ficheiros de código-fonte, pelo que as pode ler no separador **XAML**.

A partir do OpenDevelop 6.0.2, um lado não ancorado do elemento selecionado mostra a cinzento a distância até à margem do contentor ou da célula da Grid.

![O painel Caixa de ferramentas junto a uma janela OpenAvalon](../../manual/images/designer-tools.png)

Um controlo novo tem um tamanho adequado ao seu tipo: um botão tem 75 de largura e 23 de altura, definidos no XAML. Uma etiqueta ou uma caixa de verificação não tem aí um tamanho e fica do tamanho do seu texto. Experimentei isto numa versão de teste da 6.0.0 em macOS, também com uma caixa de texto e uma caixa de listagem, através da automação do IDE.

<a id="place-a-control"></a>**Outras formas de adicionar um controlo.** Selecione o controlo no painel Caixa de ferramentas e clique no design para o colocar com o tamanho habitual, ou desenhe o seu retângulo com o rato. Esc abandona a escolha. Um duplo clique ou Enter no painel Caixa de ferramentas adiciona-o ao contentor selecionado. Tudo isto também funciona num formulário. Ainda não o experimentei.

**Valores mais fáceis no painel Propriedades.** Isto é para janelas WPF. Experimentei-o numa versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` e propriedades que também podem estar vazias, como `IsChecked` de uma caixa de verificação, têm uma lista pendente com os valores conhecidos. Continua a poder escrever um valor, como `450` para um peso. `TextDecorations` não podia ser editada antes.
- `FontFamily` apresenta os tipos de letra instalados, cada um escrito nas suas próprias letras. As entradas de `TextDecorations` mostram as respetivas linhas.
- `RowDefinitions` e `ColumnDefinitions` de uma `Grid` mostram os tamanhos como texto, como `40, *, Auto`, e pode escrever aí. O botão ao lado abre uma linha para cada linha ou coluna da grelha, com o número, a unidade e o tamanho atual, e botões para inserir e eliminar. Quando insere ou elimina uma linha ou coluna, os controlos nas outras ficam onde estavam. Um **Desfazer** anula uma alteração. Quando um tamanho está ligado a dados, ou todos os tamanhos são escritos num único atributo, como `RowDefinitions="40,*"`, só os pode alterar no XAML. Não experimentei estes dois casos. Este editor só foi verificado em macOS.

**O menu Editar.** **Cortar**, **Copiar**, **Colar**, **Eliminar**, **Desfazer** e **Refazer** funcionam também no design, pelo menu e com as respetivas teclas. A partir da versão 6.0.1, funcionam também logo após um clique no separador **Design** e a partir do painel **Estrutura**. Shift+clique ou Ctrl+clique adiciona um elemento à seleção ou retira-o dela.

### Dar você mesmo o nome a um processador de eventos {#event-names}

Um nome que escreva junto a um evento no painel Propriedades também recebe o seu método.

- Prima Enter e o designer adiciona o método. Permanece no painel. Se a classe já tiver um método com este nome, o designer utiliza esse.
- Um nome que um método não possa ter, como `class`, é recusado, e o painel volta a mostrar o nome antigo.
- Apague o nome para remover o processador do elemento. O método permanece no seu código.
- A seta junto ao nome apresenta os métodos adequados ao evento. Escolha um para o utilizar. Isto funciona em C# e Visual Basic, não em F#. F4 abre a lista pelo teclado.

Numa janela WPF, um **Desfazer** anula em conjunto o nome e o novo método. Experimentei isto em janelas C#, Visual Basic e [F#](vb-fsharp-desktop.md#events-in-an-f-window) e num formulário C#. Em C#, experimentei também o nome de um método que já existia, e a lista numa janela e num formulário.

### Mover e redimensionar numa grelha de alinhamento {#raster}

Um elemento de uma janela WPF que mova ou redimensione ajusta-se a uma grelha de 8, e a grelha é mostrada no design até largar. Se escolheu outra coisa numa versão anterior, a sua escolha mantém-se.

A barra de ferramentas por cima do design tem um botão que desativa o ajuste, uma lista com outras larguras e um botão que oculta a grelha enquanto arrasta. Outro botão ativa e desativa as guias para outros elementos.

Um formulário ajusta-se inicialmente a linhas junto aos outros controlos e não mostra então nenhuma grelha. Para utilizar uma grelha, escolha **Ajustar à grelha** em **Modo de alinhamento** nas opções de grelha em **Ferramentas > Opções > Designer do Windows Forms**. Não experimentei esta definição.

Experimentei mover e redimensionar um botão numa janela WPF e redimensionar um num formulário com as definições iniciais.

### Definir o tipo de letra num só sítio {#font-area}

O painel Propriedades tem a família, o tamanho e os estilos do tipo de letra do elemento selecionado juntos num só sítio. Para um elemento WPF está na categoria **Texto** e, para um controlo Windows Forms, em **Aspeto**.

- Escolha uma família da lista, ou escreva o seu nome.
- Escolha ou escreva um tamanho. Um número sozinho é em píxeis no WPF. Para um controlo Windows Forms mantém a unidade que o tipo de letra tem, inicialmente pontos. Também pode escrever a unidade, como `18pt` ou `20px`. As janelas WPF armazenam píxeis, pelo que `18pt` passa a `24`.
- Os botões ativam e desativam negrito, itálico e sublinhado. Um controlo Windows Forms também tem um para rasurado.

Um texto que não seja um tamanho não altera nada. Um **Desfazer** anula uma alteração. Pode ainda mostrar as propriedades individuais, como `FontWeight`, para valores que os botões não têm. Só vê as propriedades individuais enquanto pesquisa no painel ou o ordena por nome.

Experimentei isto com um bloco de texto, um botão e uma etiqueta, em projetos WPF e Windows Forms com o OpenAvalon, com uma versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE. Os programadores do OpenDevelop experimentaram-no em Windows. Não experimentei a lista de famílias nem vários elementos selecionados em conjunto.

### Definir tamanho, posição e margens num só sítio {#layout-area}

As primeiras linhas da categoria **Esquema** definem o esquema do elemento selecionado, para elementos WPF e controlos Windows Forms.

| Linha | WPF | Windows Forms |
|---|---|---|
| Tamanho | Uma caixa para a largura e outra para a altura. Uma caixa vazia significa `Auto` | Uma caixa com a largura e a altura |
| Posição | | `Location`, uma caixa com X e Y |
| Alinhamento | Quatro botões para `HorizontalAlignment` e quatro para `VerticalAlignment`. Clique no ativo para voltar à predefinição | |
| `Margin`, `Padding` | Uma caixa com o valor completo: esquerda, cima, direita, baixo | O mesmo |

- Prima Enter ou saia da linha para definir um valor. Esc recupera o anterior. Os números de uma linha são definidos em conjunto.
- Para definir os quatro lados de uma vez, escreva-os na caixa, como `8,4` para esquerda e direita, e depois cima e baixo.
- O botão junto a um valor com vários números abre uma caixa para cada lado. Não experimentei isto.
- O Windows Forms só aceita aqui números inteiros. O que não for um número não altera nada.
- A marca no fim de uma linha mostra que o próprio elemento define o valor. Clique nela para voltar à predefinição.
- O botão **...** na primeira linha mostra também as propriedades individuais.

As caixas para uma largura, uma altura ou um tamanho de letra numa janela WPF têm setas e aceitam uma palavra ou uma unidade, como `Auto` ou `2in`. Um valor errado fica com uma moldura vermelha com o motivo enquanto escreve. Ainda não experimentei isto.

`BorderThickness` e `CornerRadius` numa janela WPF têm a mesma caixa nas respetivas linhas. Os cantos seguem no sentido dos ponteiros do relógio a partir do canto superior esquerdo. Um valor que não sejam quatro números, como um binding, é mostrado como texto.

### Escolher cores e pincéis {#brush-area}

Clique na cor de uma propriedade como `Background` ou `BackColor` no painel Propriedades. Abre-se um editor por baixo da linha, e cada alteração aparece de imediato no design. Clique novamente na cor, ou na cruz, para o fechar.

Para um elemento WPF, o editor tem estes separadores:

- **Sem pincel** remove o pincel.
- **Cor sólida** tem um campo onde escolher e caixas para os números da cor.
- **Gradiente** tem uma barra com as cores do gradiente e um pequeno ponteiro por baixo da barra para cada cor. Clique na barra para adicionar uma cor. Arraste o respetivo ponteiro para a mover, ou arraste-o para baixo e largue para remover a cor. Escolha **Linear** ou **Radial** por cima da barra. Os botões ao lado invertem o gradiente ou vão para a cor anterior ou seguinte.
- **Imagem** preenche a propriedade com uma imagem.
- **Recursos** tem os pincéis dos recursos da janela e as cores do sistema.

Um controlo Windows Forms tem apenas **Cor sólida** e **Recursos**. O segundo apresenta as cores com nome, como `Highlight`.

Numa caixa, Esc anula o que escreveu e, após Enter, permanece na caixa.

Enquanto pesquisa no painel, o editor continua a abrir por baixo da linha. Enquanto o painel está ordenado por nome, abre numa janela própria. Em ambos os casos, as linhas de esquema voltam a ser propriedades individuais.

Um **Desfazer** anula uma alteração de qualquer um dos editores. Experimentei as linhas de esquema, um desenho anterior das caixas para os quatro lados, a cor sólida e o gradiente com um botão e uma moldura em WPF, e as linhas de esquema e uma cor com um botão em Windows Forms. Foi em projetos com o OpenAvalon, com uma versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE. Não experimentei a imagem, o arrastamento na barra de gradiente nem vários elementos selecionados em conjunto.

### Mostrar valores de exemplo numa janela WPF {#design-data}

O texto proveniente de um data binding está vazio no design, porque o programa não está em execução. O designer mostra os valores que escreve com o prefixo `d:`. O programa ignora-os.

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

- `d:DataContext` com `d:DesignInstance` dá um objeto aos bindings. Com `IsDesignTimeCreatable=True`, o designer cria uma `Person` e mostra os respetivos valores. Sem isso, os textos com binding ficam vazios.
- `d:` antes de outra propriedade, como `d:Text`, define o seu valor apenas no design.
- `d:ItemsSource="{d:SampleData ItemCount=5}"` preenche uma lista com itens inventados. Ajustam-se aos bindings do modelo de item ou das colunas.
- Um elemento como `<d:Button>` existe apenas no design.

Uma `ListBox`, `ListView` ou `DataGrid` que arraste do painel Caixa de ferramentas recebe de imediato dados de exemplo. Para desativar isso, desmarque **Mostrar dados de exemplo em novas listas** em **Ferramentas > Opções > Editor de texto > Editor WPF**.

### Alterar propriedades comuns no próprio elemento {#suggested-actions}

Um elemento selecionado numa janela WPF tem uma lâmpada ao lado. Clique nela, ou prima Ctrl+. (a tecla de ponto).

- **Propriedades comuns** tem as propriedades que altera mais, como `Text`, `FontSize` e `Margin`. Para uma lista, `ShowSampleData` ativa e desativa os dados de exemplo.
- **Ligação** liga uma propriedade a dados. Escolha a propriedade, escreva o caminho, como `Name`, e escolha **Enlaçar**. **Remover** elimina o binding.

Experimentei os valores de exemplo e a lâmpada numa janela OpenAvalon, numa versão de desenvolvimento em macOS com Apple silicon, através da automação do IDE, não com o rato nem o teclado.

### Mover um valor para um recurso {#convert-to-resource}

Pode transformar um valor de um elemento num recurso da página e depois utilizá-lo também noutros elementos.

1. Selecione o elemento, por exemplo um botão com um `Background` vermelho.
2. No painel Propriedades, clique com o botão direito no nome da propriedade e escolha **Converter em novo recurso**.
3. Escreva um nome, como `Accent`.

O designer move o valor para os recursos da janela e faz-lhe referência:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

O comando só existe quando o próprio elemento define a propriedade, e não para um binding nem para um valor que já seja um recurso. O nome tem de ser novo. O recurso vai para o ficheiro que edita, não para `App.xaml`.

### Alterar o modelo de um controlo {#copy-template}

Um modelo diz como um controlo é desenhado. Pode partir do que o controlo tem agora: clique com o botão direito no controlo no design e escolha **Editar modelo > Editar uma cópia**. O designer escreve o modelo nos recursos da janela, com os pincéis e estilos que utiliza, e define o `Template` do controlo. Depois altere-o no XAML.

Isto acrescenta muitas linhas: um botão recebe nove pincéis e um modelo. Os nomes têm um número, como `ButtonTemplate1`. O designer recusa modelos provenientes de `App.xaml`, de outro ficheiro de recursos ou de uma biblioteca de controlos.

Um **Desfazer** anula qualquer um dos comandos. Experimentei ambos numa janela OpenAvalon, com uma versão de teste da 6.0.0 em macOS com Apple silicon, através da automação do IDE. Os modelos foram os de um botão, uma caixa de verificação, uma caixa combinada editável e um controlo de deslize, e o programa continuou a compilar. Não experimentei o Microsoft WPF, nem os casos em que o designer recusa um modelo.

### Windows Forms {#windows-forms}

Os passos são os mesmos com um formulário. Para um formulário, o painel Caixa de ferramentas tem os grupos que o Visual Studio tem para Windows Forms, como **Controlos comuns** e **Contentores**. Quando larga um controlo de outro projeto da solução, o designer adiciona a referência ao projeto. Não experimentei isso. Um botão largado torna-se um campo `button1` e código que o cria. Um `Text` alterado torna-se uma linha `button1.Text = "Clear";` e um evento torna-se uma linha como `button1.Click += ClearClicked;`. Estas linhas estão no ficheiro `.Designer.cs` do formulário. Em Visual Basic, o método recebe `Handles Button1.Click` em vez de uma linha dessas; também não experimentei isso. Uma alteração toca apenas nas suas próprias instruções em `InitializeComponent`, e estão pela ordem que o Visual Studio escreve. Não comparei o resultado com o Visual Studio.

Uma `Font` no painel Propriedades expande-se na lista de tipos de letra instalados, no tamanho e nos estilos, que estão [sempre visíveis](#font-area). Quando um formulário indica um tipo de letra que não está instalado no seu computador, o designer mantém esse nome. Não experimentei isto.

Pode editar as propriedades que um `ToolTip` ou um `ErrorProvider` atribui aos outros controlos. Selecione um controlo e o painel Propriedades mostra-as com o nome do componente, por exemplo **ToolTip on toolTip1**. Um texto vazio remove a descrição. Experimentei-o com um botão num projeto C#, numa versão de desenvolvimento em macOS com Apple silicon, através da automação do IDE. Os programadores do OpenDevelop dizem que também funciona em projetos Visual Basic.

**Imagens e textos do projeto.** O designer mostra uma imagem, um texto ou uma definição que o formulário vai buscar aos recursos ou às definições do projeto, como `Properties.Resources.logo`. Não precisa de compilar o projeto primeiro. Para escolher uma imagem, selecione um controlo como uma `PictureBox` e clique em **...** junto a `Image` no painel Propriedades. O menu apresenta as imagens dos recursos do projeto. **De ficheiro** coloca outra imagem nos recursos do formulário e **(nenhum)** remove a imagem. Se o projeto não tiver imagens, o botão abre de imediato a caixa de diálogo de ficheiros. Experimentei uma imagem e um texto num projeto C#, numa versão de teste da 6.0.0 em macOS, através da automação do IDE. Não experimentei definições, **De ficheiro** nem Visual Basic.

![Um formulário com um novo botão selecionado e as respetivas propriedades](../../manual/images/designer-properties.png)

**Mover, copiar e colar.**

- Largue um controlo em qualquer contentor, como uma célula de um `TableLayoutPanel` ou um painel de um `SplitContainer`, ou arraste-o de um contentor para outro. O designer assinala o local sob o rato.
- Um controlo colado mantém o tamanho, e um contentor copiado mantém o que tem lá dentro. Também pode colar noutro formulário.
- **Colar** coloca a cópia no contentor que selecionou.

**Definições, formatos e máscaras.** A linha **(ApplicationSettings)** no painel Propriedades liga uma propriedade a uma definição do projeto. As linhas `FormatString` de uma lista e `Mask` de uma `MaskedTextBox` têm um botão que abre uma caixa de diálogo com as escolhas habituais.

**Código que alterou à mão.** O designer pode alterar ou remover código em `InitializeComponent` que nenhum designer escreve, como `#if` ou um ciclo. A barra de estado indica a primeira linha dessas. Mantenha o seu próprio código no construtor, depois da chamada a `InitializeComponent`, ou noutro método.

Experimentei estas funções numa versão de teste da 6.0.0 em macOS com um formulário C#, através da automação do IDE: um botão num `Panel` e uma caixa de verificação num `FlowLayoutPanel`, um painel copiado com o seu botão noutro contentor, as duas caixas de diálogo e o aviso de um `#if`. Não experimentei arrastar com o rato, os outros contentores, colar noutro formulário nem **(ApplicationSettings)**.

**Alterações externas.** A partir da versão 6.0.1, quando outro programa altera o formulário, o design mostra a alteração de imediato. Enquanto o código tiver um erro de sintaxe, a última imagem permanece, esbatida, e a barra de estado indica o ficheiro e a linha. O design regressa quando o código estiver correto.

### Formulários feitos para o .NET Framework {#net-framework-forms}

O .NET utiliza um tipo de letra predefinido maior do que o .NET Framework. Um programa mostra, por isso, um formulário antigo maior do que o seu código indica, e o designer também o mostra nesse tamanho. Vê-se no código: `AutoScaleDimensions` é `6, 13` em vez de `7, 15`.

- Abrir o formulário não altera o ficheiro.
- A sua primeira alteração escreve os novos tamanhos e posições de todo o formulário, e a barra de estado indica-o. Conte com um diff grande para cada um destes formulários. Um **Desfazer** repõe tudo.
- Estes formulários mantêm os seus números: formulários localizáveis, formulários derivados de outro formulário, formulários com um tipo de letra próprio e todos os formulários de um projeto para .NET Framework ou com `ApplicationDefaultFont`.

Isto vem do código do programa e dos respetivos testes. Não o experimentei no IDE.

### Fazer duplo clique num controlo {#double-click}

Um duplo clique num controlo no design cria o processador do seu evento predefinido, ou encontra-o, e abre o código. Num formulário, isto também funciona para um componente por baixo do formulário, como o evento `Tick` de um `Timer`.

Numa janela WPF, um botão recebe `Click` e uma caixa de listagem `SelectionChanged`. O texto de um `TextBlock`, de um `Label`, de um `TextBox` e de um item de menu é, em vez disso, editado no local. Altere o texto de um botão no painel Propriedades.

Isto vem do código-fonte dos designers. Não o experimentei com o rato.

### O que foi experimentado {#what-was-tried}

Em ambos os designers, o arrastamento e o clique que seleciona foram feitos com entrada de ponteiro real. A alteração de propriedade e o evento foram executados através das ações de automação do IDE, não com o rato no painel Propriedades.

## Se a vista de design estiver vazia {#if-the-design-view-is-empty}

Compile primeiro a solução. O designer carrega o programa que a compilação criou, pelo que um projeto que nunca foi compilado não tem nada para mostrar.
