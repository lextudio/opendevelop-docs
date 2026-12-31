<!-- scripts/generate-walkthroughs.mjs가 OpenDevelop에서 생성합니다. 편집하지 말고 IDE의 텍스트를 바꾸세요. -->

# WPF 창에 데이터 표시하기

컨트롤을 데이터에 바인딩하고 같은 모양을 적용한 다음 목록을 표시합니다.

IDE의 따라 하기 **WPF 창에 데이터 표시하기** 내용입니다. IDE에서 **도움말 > 따라 하기**를 선택하면 같은 단계가 표시되고, 마친 단계에 표시가 됩니다. 웹 버전에는 없습니다.

## 1. WPF 프로젝트 만들기 {#create}

WPF 애플리케이션을 선택하고 이름을 입력한 다음 솔루션을 만듭니다. "OpenAvalon WPF Application"은 Windows, macOS, Linux에서 실행됩니다.

IDE의 단추: **새 솔루션**

## 2. 컨트롤을 다른 컨트롤에 바인딩하기 {#bind}

MainWindow.xaml을 열고 \<Grid>와 \</Grid> 사이에 다음 줄을 씁니다:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

바인딩은 속성을 데이터와 연결합니다. 여기서는 위 상자에 입력하는 내용을 텍스트가 따라갑니다.

## 3. 모든 텍스트에 같은 모양 적용하기 {#style}

\<Grid> 위에 다음 줄을 추가합니다:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

이름이 없는 스타일은 창에 넣는 모든 TextBlock에 적용됩니다. 나중에 추가하는 목록에는 자체 템플릿이 있어 이 스타일이 적용되지 않습니다. 디자인 보기에 변경 내용이 바로 나타납니다.

그런 다음 이 단계를 완료로 표시하세요.

## 4. 창에 데이터 넣기 {#data}

창의 코드를 엽니다. C#에서는 InitializeComponent 아래에, Visual Basic에서는 클래스 안에 다음 줄을 추가합니다.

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

창의 컨트롤은 창의 DataContext에서 데이터를 찾습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 5. 목록으로 표시하기 {#list}

MainWindow.xaml에서 \</StackPanel> 위에 다음 줄을 추가합니다:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

템플릿은 항목 하나의 모양을 정합니다. 프로그램이 실행 중이 아니므로 디자이너에서는 목록이 비어 있습니다.

그런 다음 이 단계를 완료로 표시하세요.

## 6. XAML 원본 생성기 켜기 {#generator}

다음 두 단계에는 C#과 OpenAvalon의 XAML 원본 생성기가 필요합니다. 생성기는 빌드할 때 XAML을 C#으로 컴파일합니다. Visual Basic 프로젝트나 Microsoft WPF용 프로젝트라면 두 단계를 건너뛰세요.

프로젝트 패널에서 프로젝트를 마우스 오른쪽 단추로 클릭하고 "프로젝트 파일 편집"을(를) 선택합니다. \<PropertyGroup> 안에 다음 줄을 추가하고 파일을 저장합니다.

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

이 생성기는 미리 보기입니다.

## 7. XAML에 C# 작성 {#expression}

MainWindow.xaml에서 \</StackPanel> 위에 다음 줄을 추가합니다.

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

\{= 다음에 오는 것은 C# 식입니다. 창을 만들 때 한 번만 계산됩니다. 바뀌는 값에는 바인딩을 사용하세요.

그런 다음 이 단계를 완료로 표시합니다.

## 8. x:Bind로 바인딩 {#xbind}

창의 코드에서 창 클래스에 다음 줄을 추가합니다.

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

MainWindow.xaml에서 \</StackPanel> 위에 다음 줄을 추가합니다.

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind는 DataContext가 아니라 창 자체에서 값을 읽으며, 이벤트에 메서드를 호출할 수도 있습니다. 빌드할 때 검사합니다. UserName을 잘못 쓰면 빌드가 중지되고 해당 줄을 알려 줍니다. 값은 기본적으로 한 번만 읽습니다. 바뀌는 값에는 Mode=OneWay를 추가하세요.

그런 다음 이 단계를 완료로 표시합니다.

## 9. 프로그램 실행하기 {#run}

F5 키를 누릅니다. 상자에 입력하면 아래 텍스트가 따라 바뀝니다. 목록에는 Basil과 Mint가 표시됩니다. 마지막 세 단계를 했다면 요일과 사용자 이름도 표시되고, 단추를 누르면 입력란이 비워집니다.

IDE의 단추: **디버깅 시작**

## 더 읽을거리 {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
