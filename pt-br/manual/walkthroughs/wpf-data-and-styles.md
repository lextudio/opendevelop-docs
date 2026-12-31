<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Mostrar dados em uma janela WPF

Vincule controles a dados, dê a eles uma aparência comum e mostre uma lista.

Este é o guia passo a passo **Mostrar dados em uma janela WPF** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um projeto WPF {#create}

Escolha um aplicativo WPF, digite um nome e crie a solução. "OpenAvalon WPF Application" funciona no Windows, macOS e Linux.

Botão no IDE: **Nova solução**

## 2. Vincular um controle a outro {#bind}

Abra MainWindow.xaml e escreva estas linhas entre \<Grid> e \</Grid>:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Uma associação (binding) conecta uma propriedade a dados; aqui, o texto acompanha o que for digitado na caixa de cima.

## 3. Dar a mesma aparência a todos os textos {#style}

Adicione estas linhas acima de \<Grid>:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Um estilo sem nome vale para todos os TextBlock que você colocar na janela. A lista que você adicionará mais tarde tem um modelo próprio, que o estilo não alcança. O modo de design mostra a alteração na hora.

Depois marque esta etapa como concluída.

## 4. Dar alguns dados à janela {#data}

Abra o código da janela. Em C#, adicione as linhas abaixo de InitializeComponent; em Visual Basic, adicione-as dentro da classe.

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

Os controles de uma janela procuram seus dados no DataContext dela.

Depois marque esta etapa como concluída.

## 5. Mostrar os dados em uma lista {#list}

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

O modelo define a aparência de cada item. No designer a lista fica vazia, porque o programa não está em execução.

Depois marque esta etapa como concluída.

## 6. Ativar o gerador de código-fonte XAML {#generator}

As duas próximas etapas precisam de C# e do gerador de código-fonte XAML do OpenAvalon, que compila o XAML para C# durante o build. Em um projeto Visual Basic, ou em um projeto para o WPF da Microsoft, pule-as.

No painel Projetos, clique com o botão direito no projeto e escolha "Editar Arquivo de Projeto". Adicione esta linha dentro de \<PropertyGroup> e salve o arquivo:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

O gerador é uma versão prévia.

## 7. Escrever C# no XAML {#expression}

Em MainWindow.xaml, adicione esta linha acima de \</StackPanel>:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

O que vem depois de \{= é uma expressão C#. Ela é calculada uma vez, quando a janela é criada; use uma associação para um valor que muda.

Depois, marque esta etapa como concluída.

## 8. Associar com x:Bind {#xbind}

Adicione estas linhas à classe da janela, no código dela:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

Em MainWindow.xaml, adicione estas linhas acima de \</StackPanel>:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind lê da própria janela, não do DataContext dela, e pode chamar um método para um evento. O build verifica: digite UserName errado e o build para, indicando a linha. Por padrão, o valor é lido uma vez; adicione Mode=OneWay para um valor que muda.

Depois, marque esta etapa como concluída.

## 9. Executar o programa {#run}

Pressione F5. Digite na caixa e o texto abaixo acompanha. A lista mostra Basil e Mint. Com as três últimas etapas, você também vê o dia e o seu nome de usuário, e o botão esvazia a caixa.

Botão no IDE: **Iniciar depuração**

## Saiba mais {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
