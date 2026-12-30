<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir programı çevirin

Programın metinlerini ayrı bir dosyada tutun ve Çevirmen'de çevirin.

Bu, IDE’deki **Bir programı çevirin** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede "Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

## 2. Metinleri bir dosyaya koyun {#texts}

Projeye sağ tıklayın, "Ekle > Yeni Öğe" komutunu seçin ve Text.resx adlı boş bir kaynak dosyası oluşturun. Dosyayı metin olarak açın ve bu satırları \</root> üstüne ekleyin:

```xml
<data name="Greeting" xml:space="preserve">
  <value>Hello, {0}!</value>
</data>
```

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Bir dil ekleyin {#language}

Text.fr.resx adlı ikinci bir boş kaynak dosyası oluşturun. .resx öncesindeki harfler dili belirtir; fr Fransızcadır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Çevirin {#translate}

Text.fr.resx dosyasını açın ve "Çevirmen" sekmesini seçin. Greeting, "Çevrilmemiş" olarak listelenir. Onu seçin, çeviriyi yazın ve dosyayı kaydedin:

```text
Bonjour, {0} !
```

Süslü ayraç içindeki bölümü atlarsanız Çevirmen bir sorun bildirir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Çeviriyi kullanın {#run}

Program.cs (Program.vb) dosyasının metnini bu satırlarla değiştirin ve F5 tuşuna basın. Program Fransızca selam verir:

C#:

```csharp
using System.Globalization;
using System.Resources;

var assembly = typeof(Program).Assembly;
var texts = new ResourceManager(assembly.GetName().Name + ".Text", assembly);
CultureInfo.CurrentUICulture = new CultureInfo("fr");
Console.WriteLine(texts.GetString("Greeting")!, "Ada");
```

Visual Basic:

```vb
Imports System.Globalization
Imports System.Resources

Module Program
    Sub Main()
        Dim assembly = GetType(Program).Assembly
        Dim texts As New ResourceManager(assembly.GetName().Name & ".Text", assembly)
        CultureInfo.CurrentUICulture = New CultureInfo("fr")
        Console.WriteLine(texts.GetString("Greeting"), "Ada")
    End Sub
End Module
```

CurrentUICulture bulunan satır olmadan program, sistemin dilini kullanır.

## 6. Öğrenmeye devam edin {#more}

Bir çeviri projesi birçok dosyanın metinlerini tek bir listede gösterir, terimleri tutarlı tutar ve bir metni kimin denetlediğini kaydeder.

[El kitabını aç](../../../manual/translation-projects.md)

## Daha fazla bilgi {#read-more}

- [Translate .resx files](../../../manual/translator.md)
