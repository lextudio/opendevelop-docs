# WPF와 Windows Forms에서 Visual Basic 및 F# 사용

WPF 또는 Windows Forms 프로그램은 Visual Basic이나 F#으로도 작성할 수 있으며, [OpenAvalon](../ui-framework/openavalon.md)을 사용하면 Windows, macOS, Linux에서 실행됩니다. 이 페이지는 각 언어에서 무엇이 작동하는지 알려 줍니다. F#에 관한 그 밖의 내용은 [F# 프로젝트](fsharp.md)를 참조하세요.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
To follow the steps in the IDE, use a walkthrough: [Your first WPF program](walkthroughs/first-wpf-program.md), [Your first Windows Forms program](walkthroughs/first-windows-forms-program.md), [Learn Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## 템플릿 {#templates}

| 템플릿 | 짧은 이름 | 언어 |
|---|---|---|
| OpenAvalon WPF Application | `openavalon.wpf` | C#, F#, Visual Basic |
| OpenAvalon Windows Forms App | `openavalon.winforms` | C#, F#, Visual Basic |
| Microsoft WPF용 .NET SDK의 WPF Application 및 WPF 라이브러리 | `wpf`, `wpflib`, `wpfcustomcontrollib`, `wpfusercontrollib` | C#, Visual Basic |
| Microsoft Windows Forms용 .NET SDK의 Windows Forms App 및 라이브러리 | `winforms`, `winformslib`, `winformscontrollib` | C#, Visual Basic |

**파일 > 새로 만들기 > 솔루션**을 선택하고 검색 상자에 `openavalon`을 입력하면 처음 두 가지를 찾을 수 있습니다. .NET SDK 자체에는 둘 다 F# 템플릿이 없습니다.

.NET SDK의 템플릿으로 만든 Visual Basic 프로젝트에는 한 가지 변경, 즉 프로젝트 파일 첫 줄의 변경이 필요합니다.

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.242">
```

[프로그램 마이그레이션](../ui-framework/migrating.md)에 더 자세한 내용이 있습니다.

## 디자이너 {#the-designer}

| | WPF | Windows Forms |
|---|---|---|
| Visual Basic | 이벤트를 포함해 작동 | 이벤트를 포함해 작동 |
| F# | 이벤트를 포함해 작동 | 사용할 수 없음. 폼을 코드로 작성 |

Visual Basic 창에서 XAML에 새 단추를 추가했고, 이벤트 단계는 거기에 `Click="okButton_Click"`을 쓰고 `MainWindow.xaml.vb`에 다음 메서드를 썼습니다.

```vb
Private Sub okButton_Click(sender As Object, e As Global.System.Windows.RoutedEventArgs)
End Sub
```

Visual Basic 폼에서 디자이너는 단추, 텍스트, 이벤트를 `Form1.Designer.vb`에 쓰고 빈 메서드를 `Form1.vb`에 썼습니다. 단계는 [시각적 디자이너](designers.md#edit-a-window-or-a-form)에 있습니다.

## F# 창의 이벤트 {#events-in-an-f-window}

F#에는 partial 클래스가 없습니다. 빌드가 `MainWindow.xaml`에서 전체 클래스 `MainWindow`를 만들기 때문에, 이벤트 메서드는 이를 상속하는 클래스에 넣습니다.

```fsharp
type Main() =
    inherit MainWindow()
    member this.okButton_Click(sender: obj, e: RoutedEventArgs) = this.Title <- "Saved"

[<STAThread; EntryPoint>]
let main _ =
    let app = Application()
    app.Run(Main())
```

`MainWindow`가 아니라 이 클래스로 프로그램을 시작하세요. `x:Name`이 있는 각 요소는 창의 필드이므로, 코드에서 이벤트를 연결할 수도 있습니다. `window.okButton.Click.Add(fun _ -> ...)`.

디자이너의 이벤트 단계는 창을 상속하는 클래스에 메서드를 추가하고 XAML에 `Click="okButton_Click"`을 씁니다. **실행 취소** 한 번으로 둘 다 되돌립니다. 새 메서드는 아직 아무것도 하지 않습니다.

```fsharp
    member this.okButton_Click(sender: obj, e: System.Windows.RoutedEventArgs) = ()
```

**OpenAvalon WPF Application** 템플릿에는 이 클래스가 있습니다. `MainWindow.fs`의 `MainWindowCode`이며, `Program.fs`가 이 클래스로 프로그램을 시작합니다. 이전에 만든 프로젝트에는 그런 클래스가 없습니다. 그러면 디자이너는 XAML을 그대로 두고, 추가할 줄을 보여 주는 메시지를 표시합니다. 클래스를 작성하고, 그 클래스로 프로그램을 시작한 다음 이벤트를 다시 선택하세요.

이벤트 목록에 [메서드 이름을 입력](designers.md#event-names)할 수도 있습니다. 그러면 디자이너가 같은 방식으로 그 이름의 메서드를 추가합니다.

메서드가 없어도 프로그램은 빌드되지만, 시작할 때 "Method 'MainWindow.okButton_Click' not found"로 멈춥니다. OpenAvalon 12.0.0-preview.225부터는 빌드가 경고합니다. 경고 `LWXSG1004`는 XAML의 줄, 메서드, 그것이 필요한 클래스를 알려 줍니다. 새 템플릿으로 만든 프로젝트에서 보았으며, 메서드를 추가하자 사라졌습니다. macOS의 6.0.0 테스트 버전에서 디자이너는 `MainWindowCode`에도 메서드를 추가했고, 프로그램이 빌드되어 시작되었습니다.

## OpenAvalon으로 빌드하기 {#building-with-librewpf-and-librewinforms}

이 프로젝트들은 Apple Silicon의 macOS, .NET 11, `OpenAvalon.Sdk` 12.0.0-preview.242에서 빌드됩니다. 12.0.0-preview.220에서는 시작도 해 보았으며, 12초 동안 계속 실행되었습니다.

| 프로젝트 | 언어 |
|---|---|
| `openavalon.wpf` | Visual Basic, F# |
| `openavalon.winforms` | Visual Basic, F# |
| 첫 줄을 바꾼 `wpf` | Visual Basic |
| 첫 줄을 바꾼 `winforms` | Visual Basic |

F# 창의 디자이너와 이벤트는 6.0.0 테스트 버전에서 IDE 자동화를 통해 시험했습니다. Windows, Linux, 또는 Windows에서만 실행되는 Microsoft WPF나 Microsoft Windows Forms를 사용하는 프로젝트는 시험하지 않았습니다.
