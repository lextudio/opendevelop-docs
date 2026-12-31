# Metin şablonları (T4)

T4 şablonu, başka bir dosya yazan `.tt` uzantılı bir dosyadır: bir sınıf, bir sabit listesi, bir metin dosyası. **Text Templating** eklentisi bu tür şablonları OpenDevelop'ta çalıştırır. Çözümün tüm şablonlarını **Araçlar > T4 Şablonlarını İşle...** ile çalıştırın.

Bu adımlar macOS'ta (Apple silicon) 6.0.0'ın bir test sürümündeki bir Console App projesiyle denendi. 5.9.8'i denemedim.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir şablonla kod üretin](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Şablon ayarlama {#set-up-a-template}

Komut yalnızca proje öğesi bir üreteç adlandıran şablonları çalıştırır. Böyle bir şablon almak için **Projeler** panelinde projeye sağ tıklayın, **Ekle > Yeni Öğe**'yi ve **Text Template (.tt)** seçeneğini seçin. OpenDevelop ardından üreteci proje dosyasına yazar. Program koduna göre **Ekle > Yeni Dosya** bunu yapmaz. İkisini de denemedim.

Satırları Visual Studio'nun yazdığı biçimde kendim yazdım:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

`Generator` öğesi olmadan komut şablonu atlar ve **Çıktı** paneli şablonun özel aracı olmadığını söyler. Üreteçler, şablonu çalıştıran `TextTemplatingFileGenerator` ile bir sınıf yazan `TextTemplatingFilePreprocessor` üreteçleridir (aşağıya bakın).

Testte `.tt` ve `.ttinclude` dosyaları Projeler panelinde listelenmedi; bu yüzden **Dosya > Aç** ile açın.

6.0.1'den başlayarak bir şablondaki `$(TargetDir)` ve `$(TargetPath)`, projenin derleme çıktısını gösterir.

## Şablon çalıştırma {#run-a-template}

`Hello.tt` şablonu şuydu:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Projeyi bir kez derledim ve ardından **Araçlar > T4 Şablonlarını İşle...** komutunu seçtim. `Hello.txt` dosyası `Line 1`, `Line 2` ve `Line 3` satırlarıyla şablonun yanında göründü. OpenDevelop'un konsoluna yazdığı günlük metninde hata yoktu. Çıktı dosyası bir bayt sırası işaretiyle başlar.

Testten notlar:

- Çıktı dosyası uzantısını `output` yönergesinden alır. Bu yönergesi olmayan bir şablon, C# projesinin kod dosyası uzantısı olan bir `.cs` dosyası yazdı.
- Şablon bir `.cs` dosyası yazdığında OpenDevelop onu proje dosyasına `DependentUpon` değeri şablon ve `AutoGen` değeri `True` olan bir `Compile` öğesi olarak ekledi ve dosya Projeler panelinde göründü.
- Bir `.ttinclude` dosyası `<#@ include file="Common.ttinclude" #>` ile okundu ve içindeki bir sınıf özelliği bloğu (`<#+ ... #>`) çalıştı: dahil edilen dosyadan bir değer çıktıda göründü.
- Şablon gövdesindeki `$(ProjectName)` metni olduğu gibi yazıldı. Program koduna göre `$(ProjectDir)` gibi proje ve çözüm yer tutucuları yönergelerin yollarında değiştirilir; yalnızca metin durumunu denedim.

## Şablonu kaydetme {#saving-a-template}

`Hello.tt` dosyasını açtım, `v1` yerine `v2` yazıp kaydettim. Komutu yeniden çalıştırmadan `Hello.txt` artık `v2` içeriyordu.

## Çalışma zamanında çalışan bir sınıf üretme {#generate-a-class-that-runs-at-run-time}

`TextTemplatingFilePreprocessor` üreteciyle çıktı metin değil bir C# sınıfıdır. `Pre.tt` şablonu için `T4Demo` ad alanında, `TransformText()` yöntemi ve `PreBase` temel sınıfı olan bir `Pre` sınıfıyla `Pre.cs` dosyasını yazdı. Onu çağıran bir program derlemedim.

## Şablonlardaki hatalar {#errors-in-a-template}

Sözdizimi hatası olan bir şablon (2. satırda `<# int x = ; #>`) çıktı dosyası yazmaz. Şablonu kaydetmek **Hata Listesi**'ne bir girdi koydu: `Broken.tt` dosyası, 2. satır ve 10. sütunla "Invalid expression term ';'". **Çıktı** panelinin **Custom Tool** kategorisinde, "Custom tool 'TextTemplatingFileGenerator' failed for" satırı ve şablonun yolundan sonra aynı ileti vardı.

Hata dahil edilen bir dosyadaysa (`<#@ include file="Common.ttinclude" #>`), girdi `Common.ttinclude` dosyasını ve o dosyadaki satırı adlandırdı. Hatayı düzeltip şablonu yeniden kaydettikten sonra girdi kayboldu ve çıktı dosyası yazıldı.

## Denenmeyenler {#not-tried}

- Windows ve Linux.
- Yeni Öğe penceresinin **Text Template (.tt)** şablonu ve bir şablon için Projeler panelinin sağ tıklama komutları.
- Visual Basic'teki şablonlar ve `assembly` ile `parameter` yönergeleri.
- Console App dışında bir projedeki şablon.
