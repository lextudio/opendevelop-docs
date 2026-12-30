<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir NuGet paketi kullanın

Başkalarının yazdığı bir kitaplığı bulun, programınıza ekleyin ve kullanın.

Bu, IDE’deki **Bir NuGet paketi kullanın** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir program oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede "Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

## 2. Bir paket ekleyin {#add}

"Kullanılabilir" sekmesinde Humanizer.Core paketini arayın ve "Humanizer Locale (en)" satırını seçin. Sağ taraf Humanizer.Core kimliğini, paketi kimin yazdığını ve lisansını gösterir. Satırdaki "Ekle" düğmesini seçin.

IDE’deki düğme: **Paketleri yönet**

## 3. Neyin değiştiğini görün {#look}

Projeye sağ tıklayın ve "Proje Dosyasını Düzenle" seçeneğini belirleyin. PackageReference bulunan bir satır, paketin adını ve sürümünü belirtir. Projeyi derleyen herkes aynı paketi alır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Paketi kullanın {#use}

Program.cs (Program.vb) dosyasının metnini bu satırlarla değiştirin:

C#:

```csharp
using Humanizer;

Console.WriteLine(DateTime.UtcNow.AddHours(-3).Humanize());
Console.WriteLine("case".ToQuantity(5));
```

Visual Basic:

```vb
Imports Humanizer

Module Program
    Sub Main()
        Console.WriteLine(Date.UtcNow.AddHours(-3).Humanize())
        Console.WriteLine("case".ToQuantity(5))
    End Sub
End Module
```

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Programı çalıştırın {#run}

F5 tuşuna basın. Program "3 hours ago" ve "5 cases" yazdırır.

## 6. Paketi güncel tutun {#update}

"Paketleri yönet" penceresi projenin paketlerini "Yüklü" sekmesinde listeler; bir paketi orada kaldırabilirsiniz. "Güncelleştirmeler" sekmesi daha yeni sürümleri gösterir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [NuGet packages](../../../manual/packages.md)
