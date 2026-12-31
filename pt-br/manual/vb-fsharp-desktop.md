# Visual Basic e F# com WPF e Windows Forms

Um programa WPF ou Windows Forms também pode ser escrito em Visual Basic ou F#, e com o [OpenAvalon](../ui-framework/openavalon.md) ele é executado no Windows, no macOS e no Linux. Esta página diz o que funciona em cada linguagem. Para todo o resto sobre F#, consulte [Projetos F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Seu primeiro programa WPF](walkthroughs/first-wpf-program.md), [Seu primeiro programa Windows Forms](walkthroughs/first-windows-forms-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Modelos {#templates}

| Modelo | Nome curto | Linguagens |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application e as bibliotecas WPF do SDK do .NET, para o WPF da Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App e as bibliotecas do SDK do .NET, para o Windows Forms da Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Escolha **Arquivo > Novo > Solução** e digite `openavalon` na caixa de pesquisa para encontrar os dois primeiros. O próprio SDK do .NET não tem modelo de F# para nenhum deles.

Um projeto Visual Basic de um modelo do SDK do .NET precisa de uma alteração, a primeira linha do arquivo de projeto:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrar um programa](../ui-framework/migrating.md) tem mais sobre isso.

## O designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funciona, incluindo eventos | Funciona, incluindo eventos |
| F# | Funciona, incluindo eventos | Não disponível. Escreva o formulário em código |

Em uma janela Visual Basic, um novo botão foi adicionado ao XAML, e a etapa do evento gravou ali `Click="okButton_Click"` e este método em `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Em um formulário Visual Basic, o designer gravou o botão, o texto e o evento dele em `Form1.Designer.vb`, e o método vazio em `Form1.vb`. [Designers visuais](designers.md#edit-a-window-or-a-form) tem os passos.

## Eventos em uma janela F# {#events-in-an-f-window}

O F# não tem classes parciais. A compilação cria a classe `MainWindow` inteira a partir de `MainWindow.xaml`, portanto os métodos de evento ficam em uma classe que herda dela:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Inicie o programa com essa classe, não com `MainWindow`. Cada elemento com um `x:Name` é um campo da janela, portanto você também pode anexar um evento no código: `window.okButton.Click.Add(fun _ -> ...)`.

A etapa de evento do designer adiciona o método à classe que herda da janela e grava `Click="okButton_Click"` no XAML. Um único **Desfazer** reverte os dois. O novo método ainda não faz nada:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

O modelo **OpenAvalon WPF Application** tem essa classe. Ela é `MainWindowCode` em `MainWindow.fs`, e `Program.fs` inicia o programa com ela. Um projeto que você criou antes não tem essa classe. O designer então deixa o XAML como está, e uma mensagem mostra a linha a adicionar. Escreva a classe, inicie o programa com ela e escolha o evento novamente.

Você também pode [digitar o nome do método](designers.md#event-names) na lista de eventos. O designer então adiciona um método com esse nome do mesmo modo.

Sem o método, o programa ainda compila, mas para na inicialização com "Method 'MainWindow.okButton_Click' not found". A partir do OpenAvalon 12.0.0-preview.225, a compilação avisa você. O aviso `LWXSG1004` nomeia a linha no XAML, o método e a classe que precisa dele. Eu o vi em um projeto do novo modelo, e ele sumiu quando adicionei o método. Em uma versão de teste da 6.0.0 no macOS, o designer também adicionou o método a `MainWindowCode`, e o programa compilou e iniciou.

## Compilação com o OpenAvalon {#building-with-librewpf-and-librewinforms}

Esses projetos compilam no macOS com Apple silicon, .NET 11 e `OpenAvalon.Sdk` 12.0.0-preview.242. Com o 12.0.0-preview.220, também os iniciei, e eles continuaram em execução por doze segundos:

| Projeto | Linguagem |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` com a primeira linha alterada | Visual Basic |
| `winforms` com a primeira linha alterada | Visual Basic |

Testei o designer e os eventos de uma janela F# em versões de teste da 6.0.0, por meio da automação do IDE. Não testei o Windows, o Linux nem projetos que usam o Microsoft WPF ou o Microsoft Windows Forms, que são executados somente no Windows.
