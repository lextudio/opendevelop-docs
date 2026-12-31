# Visual Basic e F# com WPF e Windows Forms

Um programa WPF ou Windows Forms também pode ser escrito em Visual Basic ou F#, e com o [OpenAvalon](../ui-framework/openavalon.md) funciona em Windows, macOS e Linux. Esta página diz o que funciona em cada linguagem. Para tudo o resto sobre F#, consulte [Projetos F#](fsharp.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [O seu primeiro programa WPF](walkthroughs/first-wpf-program.md), [O seu primeiro programa Windows Forms](walkthroughs/first-windows-forms-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Modelos {#templates}

| Modelo | Nome curto | Linguagens |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| WPF Application e as bibliotecas WPF do SDK .NET, para o WPF da Microsoft | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Windows Forms App e as bibliotecas do SDK .NET, para o Windows Forms da Microsoft | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

Escolha **Ficheiro > Novo > Solução** e escreva `openavalon` na caixa de pesquisa para encontrar os dois primeiros. O próprio SDK .NET não tem modelo F# para nenhum deles.

Um projeto Visual Basic criado a partir de um modelo do SDK .NET precisa de uma alteração, a primeira linha do ficheiro de projeto:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[Migrar um programa](../ui-framework/migrating.md) tem mais sobre isto.

## O designer {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | Funciona, incluindo eventos | Funciona, incluindo eventos |
| F# | Funciona, incluindo eventos | Não disponível. Escreva o formulário em código |

Numa janela Visual Basic, foi adicionado um novo botão ao XAML, e o passo do evento escreveu `Click="okButton_Click"` aí e este método em `MainWindow.xaml.vb`:

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Num formulário Visual Basic, o designer escreveu o botão, o respetivo texto e o evento em `Form1.Designer.vb`, e o método vazio em `Form1.vb`. [Designers visuais](designers.md#edit-a-window-or-a-form) tem os passos.

## Eventos numa janela F# {#events-in-an-f-window}

O F# não tem classes parciais. A compilação cria a classe `MainWindow` completa a partir de `MainWindow.xaml`, pelo que os métodos de evento vão numa classe que herda dela:

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

Arranque o programa com esta classe, não com `MainWindow`. Cada elemento com um `x:Name` é um campo da janela, pelo que também pode associar um evento em código: `window.okButton.Click.Add(fun _ -> ...)`.

O passo do evento no designer adiciona o método à classe que herda da janela e escreve `Click="okButton_Click"` no XAML. Um único **Desfazer** anula ambos. O novo método ainda não faz nada:

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

O modelo **OpenAvalon WPF Application** tem esta classe. É `MainWindowCode` em `MainWindow.fs`, e `Program.fs` arranca o programa com ela. Um projeto que tenha criado anteriormente não tem essa classe. O designer deixa então o XAML como está, e uma mensagem mostra a linha a adicionar. Escreva a classe, arranque o programa com ela e escolha novamente o evento.

Também pode [escrever o nome do método](designers.md#event-names) na lista de eventos. O designer adiciona então um método com esse nome da mesma forma.

Sem o método, o programa ainda compila, mas para no arranque com "Method 'MainWindow.okButton_Click' not found". A partir do OpenAvalon 12.0.0-preview.225, a compilação avisa-o. O aviso `LWXSG1004` indica a linha no XAML, o método e a classe que precisa dele. Vi-o num projeto do novo modelo e desapareceu quando adicionei o método. Numa versão de teste da 6.0.0 em macOS, o designer também adicionou o método a `MainWindowCode`, e o programa compilou e arrancou.

## Compilar com o OpenAvalon {#building-with-librewpf-and-librewinforms}

Estes projetos compilam em macOS com Apple silicon, .NET 11 e `OpenAvalon.Sdk` 12.0.0-preview.242. Com a 12.0.0-preview.220 também os arranquei, e mantiveram-se em execução durante doze segundos:

| Projeto | Linguagem |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| `wpf` com a primeira linha alterada | Visual Basic |
| `winforms` com a primeira linha alterada | Visual Basic |

Experimentei o designer e os eventos de uma janela F# em versões de teste da 6.0.0, através da automação do IDE. Não experimentei o Windows, o Linux nem projetos que utilizem o Microsoft WPF ou o Microsoft Windows Forms, que só funcionam em Windows.
