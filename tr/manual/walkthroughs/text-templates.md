<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir şablonla kod üretin

Elle yazması sıkıcı olacak kodu bir T4 şablonuna yazdırın.

Bu, IDE’deki **Bir şablonla kod üretin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede "Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

## 2. Şablonu yazın {#template}

"Projeler" panelinde projeye sağ tıklayın ve "Ekle > Yeni Öğe" komutunu seçin. "Text Template (.tt)" seçeneğini belirleyin, Planets.tt adını verin ve dosyanın metnini bu satırlarla değiştirin:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

\<# ile #> arasındaki metin, çalıştırılan C# kodudur. Geri kalan her şey sonuca yazılır.

Dosyayı kaydedin, ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Şablonu çalıştırın {#process}

Komut, çözümün bütün şablonlarını çalıştırır ve Planets.cs dosyasını Planets.tt dosyasının yanına yazar. Şablonu kaydetmek de aynısını yapar.

IDE’deki düğme: **T4 Şablonlarını İşle**

## 4. Üretilen kodu kullanın {#use}

Program.cs dosyasının metnini bu satırla değiştirin ve F5 tuşuna basın. Program Earth yazdırır:

```csharp
Console.WriteLine(Planets.Earth);
```

Şablona bir gezegen ekleyip kaydedin; sınıfta da yer alır. Planets.cs dosyasını asla elle değiştirmeyin.

## Daha fazla bilgi {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
