<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Mostrar dados numa janela WPF

Ligue controlos a dados, dê-lhes um aspeto comum e mostre uma lista.

Este é o guia passo a passo **Mostrar dados numa janela WPF** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um projeto WPF {#create}

Escolha uma aplicação WPF, introduza um nome e crie a solução. "OpenAvalon WPF Application" funciona em Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 2. Ligar um controlo a outro {#bind}

Abra MainWindow.xaml e escreva estas linhas entre \<Grid> e \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Uma ligação (binding) une uma propriedade a dados; aqui, o texto acompanha o que se escreve na caixa de cima.

## 3. Dar o mesmo aspeto a todos os textos {#style}

Adicione estas linhas acima de \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Um estilo sem nome aplica-se a todos os TextBlock que colocar na janela. A lista que adicionará mais tarde tem um modelo próprio, a que o estilo não chega. A vista de design mostra logo a alteração.

Depois marque este passo como concluído.

## 4. Dar alguns dados à janela {#data}

Abra o código da janela. Em C#, adicione as linhas por baixo de InitializeComponent; em Visual Basic, adicione-as dentro da classe.

C#:

```csharp
DataContext = new[] {
    new { Name = "Basil", Height = 40 },
    new { Name = "Mint", Height = 60 }
};
```

Visual Basic:

```vb
Public Sub New()
    InitializeComponent()
    DataContext = {
        New With {.Name = "Basil", .Height = 40},
        New With {.Name = "Mint", .Height = 60}
    }
End Sub
```

Os controlos de uma janela procuram os seus dados no DataContext dela.

Depois marque este passo como concluído.

## 5. Mostrá-los numa lista {#list}

Em MainWindow.xaml, adicione estas linhas acima de \</StackPanel>:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

O modelo define o aspeto de cada item. No designer a lista está vazia, porque o programa não está em execução.

Depois marque este passo como concluído.

## 6. Executar o programa {#run}

Prima F5. Escreva na caixa e o texto por baixo acompanha o que escreve. A lista mostra Basil e Mint.

Botão no IDE: **Iniciar depuração**

## Saber mais {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
