<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Verileri bir WPF penceresinde gösterin

Denetimleri verilere bağlayın, onlara ortak bir görünüm verin ve bir liste gösterin.

Bu, IDE’deki **Verileri bir WPF penceresinde gösterin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir WPF projesi oluşturun {#create}

Bir WPF uygulaması seçin, bir ad girin ve çözümü oluşturun. "OpenAvalon WPF Application" Windows, macOS ve Linux'ta çalışır.

IDE’deki düğme: **Yeni çözüm**

## 2. Bir denetimi başka bir denetime bağlayın {#bind}

MainWindow.xaml dosyasını açın ve bu satırları \<Grid> ile \</Grid> arasına yazın:

```xml
<StackPanel Margin="20">
    <TextBox x:Name="NameBox" Text="World" />
    <TextBlock Text="{Binding Text, ElementName=NameBox, StringFormat='Hello, {0}!'}" />
</StackPanel>
```

Bağlama, bir özelliği verilerle ilişkilendirir; burada metin, yukarıdaki kutuya yazılanı izler.

## 3. Bütün metinlere aynı görünümü verin {#style}

Bu satırları \<Grid> üstüne ekleyin:

```xml
<Window.Resources>
    <Style TargetType="TextBlock">
        <Setter Property="FontSize" Value="24" />
        <Setter Property="Foreground" Value="SteelBlue" />
    </Style>
</Window.Resources>
```

Adı olmayan bir stil, pencereye koyduğunuz her TextBlock için geçerlidir. Daha sonra ekleyeceğiniz listenin kendi şablonu vardır; stil ona etki etmez. Tasarım görünümü değişikliği hemen gösterir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Pencereye veri verin {#data}

Pencerenin kodunu açın. Bu satırları C#'ta InitializeComponent altına, Visual Basic'te ise sınıfın içine ekleyin.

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

Bir pencerenin denetimleri verilerini o pencerenin DataContext özelliğinde arar.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Verileri bir listede gösterin {#list}

MainWindow.xaml dosyasında bu satırları \</StackPanel> üstüne ekleyin:

```xml
<ListBox ItemsSource="{Binding}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Name}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Şablon, tek bir öğenin nasıl görüneceğini belirler. Program çalışmadığı için liste tasarımcıda boştur.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. XAML kaynak oluşturucusunu açın {#generator}

Sonraki iki adım C# ve OpenAvalon'un XAML kaynak oluşturucusunu gerektirir; bu oluşturucu derleme sırasında XAML'i C#'a derler. Visual Basic projesinde veya Microsoft'un WPF'si için bir projede bu adımları atlayın.

Projeler panelinde projeye sağ tıklayın ve "Proje Dosyasını Düzenle" komutunu seçin. Bu satırı \<PropertyGroup> içine ekleyin ve dosyayı kaydedin:

```xml
<UseOpenAvalonXamlSourceGenerator>true</UseOpenAvalonXamlSourceGenerator>
```

Oluşturucu bir önizlemedir.

## 7. XAML içinde C# yazın {#expression}

MainWindow.xaml dosyasında bu satırı \</StackPanel> satırının üstüne ekleyin:

```xml
<TextBlock Text="{= $'Today is {DateTime.Today.DayOfWeek}'}" />
```

\{= işaretinden sonra gelen kısım bir C# ifadesidir. Pencere oluşturulurken bir kez hesaplanır; değişen bir değer için bağlama kullanın.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 8. x:Bind ile bağlayın {#xbind}

Pencerenin kodunda pencere sınıfına şu satırları ekleyin:

```csharp
public string UserName => Environment.UserName;

void Clear() => NameBox.Text = "";
```

MainWindow.xaml dosyasında bu satırları \</StackPanel> satırının üstüne ekleyin:

```xml
<TextBlock Text="{x:Bind UserName}" />
<Button Content="Clear" Click="{x:Bind Clear}" />
```

x:Bind, DataContext'ten değil pencerenin kendisinden okur ve bir olay için yöntem çağırabilir. Derleme bunu denetler: UserName'i yanlış yazarsanız derleme durur ve satırı bildirir. Değer varsayılan olarak bir kez okunur; değişen bir değer için Mode=OneWay ekleyin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 9. Programı çalıştırın {#run}

F5 tuşuna basın. Kutuya yazın; alttaki metin de değişir. Listede Basil ve Mint görünür. Son üç adımla haftanın gününü ve kullanıcı adınızı da görürsünüz, düğme de kutuyu boşaltır.

IDE’deki düğme: **Hata ayıklamayı başlat**

## Daha fazla bilgi {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
