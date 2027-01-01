# Görsel tasarımcılar

Tasarımcı, bir pencereyi veya formu görünüşüyle, kodunun yanında gösterir. OpenDevelop'ta WPF programlarının XAML dosyaları için bir, Windows Forms için bir tasarımcı vardır.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk WPF programınız](walkthroughs/first-wpf-program.md), [Verileri bir WPF penceresinde gösterin](walkthroughs/wpf-data-and-styles.md), [İlk Windows Forms programınız](walkthroughs/first-windows-forms-program.md).
<!-- /walkthroughs -->

## Tasarım görünümü {#the-design-view}

Bir `.xaml` dosyasını veya bir formun ana dosyasını açtığınızda düzenleyici iki bölüm gösterir: üstte tasarım, altta kod. Tasarımın altındaki sekmeler iki görünüm arasında geçiş yapar. Sekmelerin üstündeki bir satır, resmi hangi tasarımcının çizdiğini söyler, örneğin "Rendered by OpenAvalon design host".

![Bir pencerenin tasarım görünümü, altında XAML'si](../../manual/images/designer.png)

Tasarımın üstündeki araç çubuğunda resmin yakınlaştırması bulunur. Seçili öğenin özelliklerini görmek için **Görünüm** menüsünden **Özellikler**'i seçin. **Görünüm > Ana Hat** öğeleri ağaç olarak gösterir.

### Bir bölüme daha fazla yer verme {#split-bar}

Sekmeli çubuk tasarım ile kod arasında yer alır. İki bölümden birini büyütmek için onu sürükleyin. Düğmeleri iki bölümün yerini değiştirir, ikincisini kendi penceresine taşır, onları yan yana veya üst üste koyar ve ikincisini katlar. Bunu henüz denemedim.

### Tasarımın yanında XAML yazma {#live-design}

Bir WPF penceresinin tasarımı, altında yazdığınız XAML'yi son tuştan yaklaşık yarım saniye sonra izler. Tasarımdaki bir değişiklik XAML'de hemen görünür. Açık bir tasarım, derlemeden sonra değişen denetimleri de gösterir.

XAML'de hata varken son eksiksiz tasarım kalır ve durum satırı neyin yanlış olduğunu söyler. XAML yeniden doğru olana kadar tasarımda hiçbir şeyi değiştiremezsiniz. Dosya yazdığınızı korur.

Bunu henüz denemedim.

::: warning 6.0.0'dan güncelleştirme
6.0.0'da **Tasarım** sekmesine tıkladıktan sonra yazdığınız metin kaydedilen dosyada eksik olabilir. Sürüm 6.0.1 bunu onarır. [Güncelleştirmeler](installation.md#updates) bölümüne bakın.
:::

## WPF programları {#wpf-programs}

Windows'ta Microsoft WPF kullanan bir program, Microsoft'un kendi tasarım ana bilgisayarı tarafından çizilir. macOS ve Linux'ta bu ana bilgisayar yoktur; bu yüzden tasarım görünümü projenin yalnızca Windows'ta çalışan Microsoft WPF kullandığını söyler. OpenAvalon kullanan bir program her sistemde çizilir. [Bir WPF veya Windows Forms programını taşıma](../ui-framework/migrating.md) ve [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfalarına bakın.

## Windows Forms programları {#windows-forms-programs}

Bir formu OpenAvalon'un tasarım ana bilgisayarı çizer. Sekmeler **Tasarım** ve **Kaynak**'tır. Microsoft'un Windows Forms'u için yapılmış bir form için [Bir WPF veya Windows Forms programını taşıma](../ui-framework/migrating.md#windows-forms) bölümüne bakın.

## Bir pencereyi veya formu düzenleme {#edit-a-window-or-a-form}

OpenDevelop'un kendisi bir OpenAvalon programıdır ve OpenAvalon, her sistemde çalışan tasarımcıdır. Bu adımlar bir OpenAvalon penceresiyle denendi; Windows Forms farkları aşağıdadır. Yalnızca Windows'ta var olan Microsoft WPF ve Microsoft Windows Forms tasarımcıları denenmedi.

1. **Araç Kutusu** panelini gösterin. Ekleyebileceğiniz denetimleri Visual Studio'nun gruplarında listeler: bir WPF penceresi için **Ortak WPF Denetimleri** ve **Tüm WPF Denetimleri**. Kendi projenizin ve başvurularının denetimleri önce gelir. Listeyi kaydırın veya daraltmak için üstteki kutuya yazın.
2. Panelden bir denetimi tasarımın üzerine sürükleyin. Tasarımcı XAML'ye bir öğe ekler ve onu seçer. [Başka yollar](#place-a-control) da vardır.
3. Seçmek için tasarımda bir öğeye tıklayın veya **Görünüm > Ana Hat** içinden seçin. **Özellikler** paneli özelliklerini gösterir. Bir düğmenin `Content` özelliği gibi birini değiştirin; XAML de onunla değişir. Çizilen pencerenin başlık çubuğuna tıklamak pencerenin kendisini seçer, tasarımın yanına tıklamak hiçbir şey seçmez.
4. Öğenin olaylarını listelemek için Özellikler panelindeki şimşek düğmesine basın. `Click` adına çift tıklayın; tasarımcı XAML'ye `Click="Button_Click"`, `MainWindow.xaml.cs` dosyasına boş bir `Button_Click` yöntemi ekler ve yöntemi açar. [Adı kendiniz seçmek](#event-names) için olayın yanına yazın ve Enter tuşuna basın.
5. Dosyayı kaydedin. Değişiklikler kaynak dosyalarındadır; bu yüzden onları **XAML** sekmesinde okuyabilirsiniz.

OpenDevelop 6.0.2'den itibaren seçili öğenin sabitlenmemiş bir kenarı, kapsayıcının veya Grid hücresinin kenarına olan uzaklığını gri renkte gösterir.

![Bir OpenAvalon penceresinin yanında Araç Kutusu paneli](../../manual/images/designer-tools.png)

Yeni bir denetimin boyutu türüne uygundur: bir düğme XAML'de ayarlanmış 75 genişliğinde ve 23 yüksekliğindedir. Bir etiket veya onay kutusunda boyut yoktur ve metni kadar büyüktür. Bunu 6.0.0'ın bir test sürümünde macOS'ta, bir metin kutusu ve liste kutusuyla da, IDE'nin otomasyonu aracılığıyla denedim.

<a id="place-a-control"></a>**Denetim eklemenin diğer yolları.** Araç Kutusu panelinde denetimi seçin, ardından olağan boyutuyla yerleştirmek için tasarıma tıklayın veya dikdörtgenini fareyle çizin. Esc seçimden vazgeçer. Araç Kutusu panelinde çift tıklama veya Enter, denetimi seçili kapsayıcıya ekler. Bunların hepsi form için de çalışır. Henüz denemedim.

**Özellikler panelinde daha kolay değerler.** Bu WPF pencereleri içindir. 6.0.0'ın bir test sürümünde Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla denedim.

- `FontWeight`, `FontStyle`, `FontStretch`, `Cursor`, `TextDecorations` ve bir onay kutusunun `IsChecked` özelliği gibi boş da olabilen özelliklerde bilinen değerlerin açılır listesi vardır. Ağırlık için `450` gibi bir değeri yine yazabilirsiniz. `TextDecorations` daha önce düzenlenemiyordu.
- `FontFamily`, yüklü yazı tiplerini her biri kendi harfleriyle yazılmış olarak listeler. `TextDecorations` girdileri çizgilerini gösterir.
- Bir `Grid`'in `RowDefinitions` ve `ColumnDefinitions` özellikleri boyutları `40, *, Auto` gibi metin olarak gösterir ve oraya yazabilirsiniz. Yanındaki düğme, her satır veya sütun için numarası, birimi ve o anki boyutuyla bir satır ile ekleme ve silme düğmeleri açar. Bir satır veya sütun eklediğinizde ya da sildiğinizde diğerlerindeki denetimler oldukları yerde kalır. Tek bir **Geri Al** tek bir değişikliği geri alır. Bir boyut veriye bağlıysa veya bütün boyutlar `RowDefinitions="40,*"` gibi tek bir öznitelikte yazılmışsa onları yalnızca XAML'de değiştirebilirsiniz. Bu iki durumu denemedim. Bu düzenleyici yalnızca macOS'ta denetlendi.

**Düzen menüsü.** **Kes**, **Kopyala**, **Yapıştır**, **Sil**, **Geri Al** ve **Yinele** tasarımda da menüden ve tuşlarıyla çalışır. 6.0.1'den başlayarak, **Tasarım** sekmesine tıkladıktan hemen sonra ve **Ana Hat** panelinden de çalışır. Shift+tıklama veya Ctrl+tıklama bir öğeyi seçime ekler veya seçimden çıkarır.

### Bir olay işleyicisine kendiniz ad verme {#event-names}

Özellikler panelinde bir olayın yanına yazdığınız ad da yöntemini alır.

- Enter tuşuna basın; tasarımcı yöntemi ekler. Panelde kalırsınız. Sınıfta bu adda bir yöntem zaten varsa tasarımcı onu kullanır.
- `class` gibi bir yöntemin alamayacağı bir ad reddedilir ve panel eski adı yeniden gösterir.
- İşleyiciyi öğeden kaldırmak için adı silin. Yöntem kodunuzda kalır.
- Adın yanındaki ok, olaya uyan yöntemleri listeler. Kullanmak için birini seçin. Bu C# ve Visual Basic'te çalışır, F#'ta çalışmaz. F4 listeyi klavyeden açar.

Bir WPF penceresinde tek bir **Geri Al**, adı ve yeni yöntemi birlikte geri alır. Bunu C#, Visual Basic ve [F#](vb-fsharp-desktop.md#events-in-an-f-window) pencerelerinde ve bir C# formunda denedim. C#'ta, zaten var olan bir yöntemin adını ve bir pencere ile formdaki listeyi de denedim.

### Izgarada taşıma ve yeniden boyutlandırma {#raster}

Taşıdığınız veya yeniden boyutlandırdığınız bir WPF penceresi öğesi 8'lik bir ızgaraya yapışır ve ızgara siz bırakana kadar tasarımda görünür. Daha eski bir sürümde başka bir şey seçtiyseniz seçiminiz kalır.

Tasarımın üstündeki araç çubuğunda yapışmayı kapatan bir düğme, diğer genişliklerin listesi ve sürüklerken ızgarayı gizleyen bir düğme vardır. Başka bir düğme diğer öğelere göre kılavuz çizgilerini açıp kapatır.

Bir form başlangıçta diğer denetimlerdeki çizgilere yapışır ve o zaman ızgara göstermez. Izgara kullanmak için **Araçlar > Seçenekler > Windows Forms Tasarımcısı** altındaki ızgara seçeneklerinde **Hizalama Modu** için **Izgaraya Hizala**'yı seçin. Bu ayarı denemedim.

Bir WPF penceresinde bir düğmeyi taşıyıp yeniden boyutlandırmayı ve bir formda ilk ayarlarla bir düğmeyi yeniden boyutlandırmayı denedim.

### Yazı tipini tek bir yerde ayarlama {#font-area}

Özellikler panelinde seçili öğenin yazı tipinin ailesi, boyutu ve stilleri tek bir yerde bir aradadır. WPF öğesinde **Text**, Windows Forms denetiminde **Appearance** kategorisindedir.

- Listeden bir aile seçin veya adını yazın.
- Bir boyut seçin veya yazın. WPF'de yalnız bir sayı piksel cinsindendir. Windows Forms denetiminde yazı tipinin sahip olduğu birimi, başlangıçta puntoyu korur. `18pt` veya `20px` gibi birimi de yazabilirsiniz. WPF pencereleri piksel saklar; bu yüzden `18pt`, `24` olur.
- Düğmeler kalın, italik ve altı çizili özelliklerini açıp kapatır. Windows Forms denetiminde üstü çizili için de bir düğme vardır.

Boyut olmayan bir metin hiçbir şeyi değiştirmez. Tek bir **Geri Al** tek bir değişikliği geri alır. Düğmelerin sahip olmadığı değerler için `FontWeight` gibi tek tek özellikleri yine gösterebilirsiniz. Panelde arama yaparken veya ada göre sıralarken yalnızca tek tek özellikleri görürsünüz.

Bunu bir metin bloğu, bir düğme ve bir etiketle, OpenAvalon kullanan WPF ve Windows Forms projelerinde, 6.0.0'ın bir test sürümüyle Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla denedim. OpenDevelop geliştiricileri Windows'ta denedi. Aileler listesini veya birlikte seçilen birkaç öğeyi denemedim.

### Boyutu, konumu ve kenar boşluklarını tek bir yerde ayarlama {#layout-area}

**Layout** kategorisinin ilk satırları, WPF öğeleri ve Windows Forms denetimleri için seçili öğenin yerleşimini ayarlar.

| Satır | WPF | Windows Forms |
|---|---|---|
| Boyut | Genişlik ve yükseklik için birer kutu. Boş kutu `Auto` demektir | Genişlik ve yüksekliğin bulunduğu tek kutu |
| Konum | | `Location`, X ve Y'nin bulunduğu tek kutu |
| Hizalama | `HorizontalAlignment` ve `VerticalAlignment` için dörder düğme. Varsayılana dönmek için etkin olana tıklayın | |
| `Margin`, `Padding` | Tüm değerin bulunduğu tek kutu: sol, üst, sağ, alt | Aynı |

- Bir değeri ayarlamak için Enter tuşuna basın veya satırdan ayrılın. Esc eskisini geri getirir. Bir satırın sayıları birlikte ayarlanır.
- Dört kenarı birden ayarlamak için onları kutuya yazın, örneğin sol ve sağ, ardından üst ve alt için `8,4`.
- Birkaç sayılı bir değerin yanındaki düğme her kenar için bir kutu açar. Bunu denemedim.
- Windows Forms burada yalnızca tam sayı kabul eder. Sayı olmayan bir şey hiçbir şeyi değiştirmez.
- Satırın sonundaki işaret, değeri öğenin kendisinin ayarladığını gösterir. Varsayılana dönmek için ona tıklayın.
- İlk satırdaki **...** düğmesi tek tek özellikleri de gösterir.

Bir WPF penceresinde genişlik, yükseklik veya yazı tipi boyutu kutularının okları vardır ve `Auto` veya `2in` gibi bir sözcük ya da birim alır. Yanlış bir değer, yazarken nedeniyle birlikte kırmızı bir çerçeve alır. Bunu henüz denemedim.

Bir WPF penceresinde `BorderThickness` ve `CornerRadius` kendi satırlarında aynı kutuya sahiptir. Köşeler sol üstten saat yönünde gider. Bağlama gibi dört sayı olmayan bir değer metin olarak gösterilir.

### Renk ve fırça seçme {#brush-area}

Özellikler panelinde `Background` veya `BackColor` gibi bir özelliğin rengine tıklayın. Satırın altında bir düzenleyici açılır ve her değişiklik tasarımda hemen görünür. Kapatmak için renge yeniden veya çarpıya tıklayın.

Bir WPF öğesi için düzenleyicide şu sekmeler vardır:

- **Fırça yok**, fırçayı kaldırır.
- **Düz renk** içinde seçmek için bir alan ve rengin sayıları için kutular vardır.
- **Gradyan** içinde gradyanın renklerini gösteren bir çubuk ve çubuğun altında her renk için küçük bir işaretçi vardır. Renk eklemek için çubuğa tıklayın. Taşımak için işaretçisini sürükleyin veya rengi kaldırmak için işaretçiyi aşağı sürükleyip bırakın. Çubuğun üstünde **Doğrusal** veya **Radyal** seçin. Yanlarındaki düğmeler gradyanı ters çevirir veya önceki ya da sonraki renge gider.
- **Resim**, özelliği bir resimle doldurur.
- **Kaynaklar** içinde pencerenin kaynaklarındaki fırçalar ve sistem renkleri vardır.

Windows Forms denetiminde yalnızca **Düz renk** ve **Kaynaklar** vardır. İkincisi `Highlight` gibi adlı renkleri listeler.

Bir kutuda Esc yazdığınızı geri alır; Enter'dan sonra kutuda kalırsınız.

Panelde arama yaparken düzenleyici yine satırın altında açılır. Paneli ada göre sıraladığınızda kendi penceresinde açılır. İki durumda da yerleşim satırları yeniden tek tek özelliklerdir.

Tek bir **Geri Al**, iki düzenleyiciden birinin tek bir değişikliğini geri alır. Yerleşim satırlarını, dört kenar kutularının daha eski bir tasarımını, WPF'de bir düğme ve bir kenarlıkla düz rengi ve gradyanı, Windows Forms'ta bir düğmeyle yerleşim satırlarını ve bir rengi denedim. Bunlar OpenAvalon kullanan projelerde, 6.0.0'ın bir test sürümüyle Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla yapıldı. Resmi, gradyan çubuğunda sürüklemeyi veya birlikte seçilen birkaç öğeyi denemedim.

### WPF penceresinde örnek değerler gösterme {#design-data}

Veri bağlamasından gelen metin, program çalışmadığı için tasarımda boştur. Tasarımcı `d:` ön ekiyle yazdığınız değerleri gösterir. Program onları yok sayar.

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

- `d:DesignInstance` ile `d:DataContext`, bağlamalara bir nesne verir. `IsDesignTimeCreatable=True` ile tasarımcı bir `Person` oluşturur ve değerlerini gösterir. Bu olmadan bağlı metinler boş kalır.
- `d:Text` gibi başka bir özelliğin önündeki `d:`, değerini yalnızca tasarımda ayarlar.
- `d:ItemsSource="{d:SampleData ItemCount=5}"`, bir listeyi uydurma öğelerle doldurur. Öğe şablonunun veya sütunların bağlamalarına uyarlar.
- `<d:Button>` gibi bir öğe yalnızca tasarımdadır.

Araç Kutusu panelinden sürüklediğiniz bir `ListBox`, `ListView` veya `DataGrid` hemen örnek veri alır. Bunu kapatmak için **Araçlar > Seçenekler > Metin Düzenleyicisi > WPF Düzenleyicisi** altındaki **Yeni listelerde örnek verileri göster** seçeneğinin işaretini kaldırın.

### Öğede ortak özellikleri değiştirme {#suggested-actions}

Bir WPF penceresinde seçili öğenin yanında bir ampul vardır. Ona tıklayın veya Ctrl+. (nokta tuşu) tuşlarına basın.

- **Ortak Özellikler** içinde `Text`, `FontSize` ve `Margin` gibi en sık değiştirdiğiniz özellikler vardır. Bir liste için `ShowSampleData` örnek verileri açıp kapatır.
- **Bağlama** bir özelliği veriye bağlar. Özelliği seçin, `Name` gibi yolu yazın ve **Bağla**'yı seçin. **Kaldır** bağlamayı siler.

Örnek değerleri ve ampulü Apple silicon işlemcili macOS'ta bir geliştirme derlemesinde bir OpenAvalon penceresinde, fare veya klavyeyle değil IDE'nin otomasyonu aracılığıyla denedim.

### Bir değeri kaynağa taşıma {#convert-to-resource}

Bir öğenin bir değerini sayfanın kaynağına dönüştürebilir ve sonra başka öğeler için de kullanabilirsiniz.

1. Öğeyi seçin, örneğin `Background` değeri kırmızı olan bir düğme.
2. Özellikler panelinde özelliğin adına sağ tıklayın ve **Yeni Kaynağa Dönüştür...** komutunu seçin.
3. `Accent` gibi bir ad yazın.

Tasarımcı değeri pencerenin kaynaklarına taşır ve ona başvurur:

```xml
<Window.Resources>
  <SolidColorBrush x:Key="Accent" Color="Red" />
</Window.Resources>
...
<Button Background="{StaticResource Accent}" />
```

Komut yalnızca özelliği öğenin kendisi ayarladığında vardır; bir bağlama veya zaten kaynak olan bir değer için yoktur. Ad yeni olmalıdır. Kaynak `App.xaml` dosyasına değil, düzenlediğiniz dosyaya gider.

### Bir denetimin şablonunu değiştirme {#copy-template}

Şablon, bir denetimin nasıl çizildiğini belirtir. Denetimin şu anki şablonundan başlayabilirsiniz: tasarımda denetime sağ tıklayın ve **Şablonu Düzenle > Kopyayı Düzenle** komutunu seçin. Tasarımcı şablonu, kullandığı fırçalar ve stillerle pencerenin kaynaklarına yazar ve denetimin `Template` özelliğini ayarlar. Sonra onu XAML'de değiştirin.

Bu çok satır ekler: bir düğme dokuz fırça ve bir şablon alır. Adlarda `ButtonTemplate1` gibi bir numara vardır. Tasarımcı `App.xaml`'den, başka bir kaynak dosyasından veya bir denetim kitaplığından gelen şablonları reddeder.

Tek bir **Geri Al** iki komuttan birini geri alır. İkisini de bir OpenAvalon penceresinde, 6.0.0'ın bir test sürümüyle Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla denedim. Şablonlar bir düğmenin, bir onay kutusunun, düzenlenebilir bir açılır kutunun ve bir kaydırıcınındı ve program yine derlendi. Microsoft WPF'yi ve tasarımcının bir şablonu reddettiği durumları denemedim.

### Windows Forms {#windows-forms}

Adımlar formda da aynıdır. Form için Araç Kutusu panelinde, **Ortak Denetimler** ve **Kapsayıcılar** gibi Visual Studio'nun Windows Forms için sahip olduğu gruplar vardır. Çözümün başka bir projesinden bir denetim bıraktığınızda tasarımcı proje başvurusunu ekler. Bunu denemedim. Bırakılan bir düğme, bir `button1` alanı ve onu oluşturan kod olur. Değiştirilen bir `Text`, `button1.Text = "Clear";` satırı olur; bir olay da `button1.Click += ClearClicked;` gibi bir satır olur. Bu satırlar formun `.Designer.cs` dosyasındadır. Visual Basic'te yöntem, böyle bir satır yerine `Handles Button1.Click` alır; bunu da denemedim. Bir değişiklik yalnızca `InitializeComponent` içindeki kendi deyimlerine dokunur ve bunlar Visual Studio'nun yazdığı sıradadır. Sonucu Visual Studio ile karşılaştırmadım.

Özellikler panelindeki bir `Font`, yüklü yazı tiplerinin listesine, boyuta ve [her zaman görünür](#font-area) olan stillere açılır. Bir form bilgisayarınızda yüklü olmayan bir yazı tipini adlandırdığında tasarımcı o adı korur. Bunu denemedim.

Bir `ToolTip` veya `ErrorProvider` bileşeninin diğer denetimlere verdiği özellikleri düzenleyebilirsiniz. Bir denetim seçin; Özellikler paneli onları bileşenin adıyla gösterir, örneğin **ToolTip on toolTip1**. Boş bir metin araç ipucunu kaldırır. Bunu bir C# projesindeki bir düğme için, Apple silicon işlemcili macOS'ta bir geliştirme derlemesinde, IDE'nin otomasyonu aracılığıyla denedim. OpenDevelop geliştiricileri Visual Basic projelerinde de çalıştığını söylüyor.

**Projenin resimleri ve metinleri.** Tasarımcı, formun projenin kaynaklarından veya ayarlarından aldığı bir resmi, metni veya ayarı gösterir, örneğin `Properties.Resources.logo`. Projeyi önce derlemeniz gerekmez. Bir resim seçmek için `PictureBox` gibi bir denetim seçin ve Özellikler panelinde `Image` yanındaki **...** düğmesine tıklayın. Menü projenin kaynaklarındaki resimleri listeler. **Dosyadan...**, formun kaynaklarına başka bir resim koyar, **(yok)** resmi kaldırır. Projede resim yoksa düğme dosya iletişim kutusunu hemen açar. Bir resmi ve bir metni bir C# projesinde, 6.0.0'ın bir test sürümünde macOS'ta, IDE'nin otomasyonu aracılığıyla denedim. Ayarları, **Dosyadan...** seçeneğini veya Visual Basic'i denemedim.

![Yeni bir düğme seçili bir form ve düğmenin özellikleri](../../manual/images/designer-properties.png)

**Taşıma, kopyalama ve yapıştırma.**

- Bir `TableLayoutPanel` hücresi veya `SplitContainer` panellerinden biri gibi herhangi bir kapsayıcıya bir denetim bırakın ya da bir kapsayıcıdan diğerine sürükleyin. Tasarımcı farenin altındaki yeri işaretler.
- Yapıştırılan bir denetim boyutunu korur, kopyalanan bir kapsayıcı da içindekileri korur. Başka bir forma da yapıştırabilirsiniz.
- **Yapıştır**, kopyayı seçtiğiniz kapsayıcıya koyar.

**Ayarlar, biçimler ve maskeler.** Özellikler panelindeki **(ApplicationSettings)** satırı bir özelliği projenin bir ayarına bağlar. Bir listenin `FormatString` satırı ve bir `MaskedTextBox`'ın `Mask` satırı, olağan seçenekleri içeren bir iletişim kutusu açan bir düğmeye sahiptir.

**Elle değiştirdiğiniz kod.** Tasarımcı, `#if` veya döngü gibi hiçbir tasarımcının yazmadığı `InitializeComponent` içindeki kodu değiştirebilir veya kaldırabilir. Durum çubuğu böyle ilk satırı adlandırır. Kendi kodunuzu oluşturucuda, `InitializeComponent` çağrısından sonra veya başka bir yöntemde tutun.

Bunları 6.0.0'ın bir test sürümünde macOS'ta bir C# formuyla, IDE'nin otomasyonu aracılığıyla denedim: bir `Panel` içinde bir düğme ve bir `FlowLayoutPanel` içinde bir onay kutusu, düğmesiyle birlikte başka bir kapsayıcıya kopyalanmış bir panel, iki iletişim kutusu ve `#if` uyarısı. Fareyle sürüklemeyi, diğer kapsayıcıları, başka bir forma yapıştırmayı veya **(ApplicationSettings)**'i denemedim.

**Dışarıdan yapılan değişiklikler.** 6.0.1'den başlayarak, başka bir program formu değiştirdiğinde tasarım değişikliği hemen gösterir. Kodda bir sözdizimi hatası olduğu sürece son görüntü soluk olarak kalır ve durum çubuğu dosyayı ve satırı belirtir. Kod düzeldiğinde tasarım geri gelir.

### .NET Framework için yapılmış formlar {#net-framework-forms}

.NET, .NET Framework'ten daha büyük bir varsayılan yazı tipi kullanır. Bu yüzden bir program eski bir formu kodunun söylediğinden daha büyük gösterir ve tasarımcı da onu o boyutta gösterir. Bunu kodda görürsünüz: `AutoScaleDimensions`, `7, 15` yerine `6, 13`'tür.

- Formu açmak dosyayı değiştirmez.
- İlk değişikliğiniz bütün formun yeni boyutlarını ve konumlarını yazar ve durum çubuğu bunu söyler. Böyle her form için büyük bir fark bekleyin. Tek bir **Geri Al** her şeyi geri alır.
- Şu formlar sayılarını korur: yerelleştirilebilir formlar, başka bir formdan türeyen formlar, kendi yazı tipi olan formlar ve .NET Framework için olan veya `ApplicationDefaultFont` kullanan bir projenin bütün formları.

Bu, programın kodundan ve testlerinden gelir. IDE'de denemedim.

### Bir denetime çift tıklama {#double-click}

Tasarımda bir denetime çift tıklamak varsayılan olayının işleyicisini oluşturur veya bulur ve kodu açar. Formda bu, formun altındaki bir bileşen için de çalışır, örneğin bir `Timer`'ın `Tick` olayı.

Bir WPF penceresinde düğme `Click`, liste kutusu `SelectionChanged` alır. `TextBlock`, `Label`, `TextBox` ve menü öğesinin metni ise yerinde düzenlenir. Bir düğmenin metnini Özellikler panelinde değiştirin.

Bu, tasarımcıların kaynak kodundan gelir. Fareyle denemedim.

### Neler denendi {#what-was-tried}

İki tasarımcıda da sürükleme ve seçen tıklama gerçek işaretçi girişiyle yapıldı. Özellik değişikliği ve olay, Özellikler panelinde fareyle değil IDE'nin otomasyon eylemleriyle çalıştırıldı.

## Tasarım görünümü boşsa {#if-the-design-view-is-empty}

Önce çözümü derleyin. Tasarımcı, derlemenin oluşturduğu programı yükler; bu yüzden hiç derlenmemiş bir projenin gösterecek bir şeyi yoktur.
