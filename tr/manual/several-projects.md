# Bir çözümde birkaç proje

Gerçek bir program çoğu zaman birden fazla projedir: bir uygulama ve kullandığı bir sınıf kitaplığı. Bu sayfa tam olarak bunu oluşturur ve çalıştırır. **Projeler** panelinin diğer komutları için [Projeler ve çözümler](projects.md) sayfasına bakın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Birkaç projeyle çalışın](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Uygulamayla başlayın {#start-with-the-app}

[İlk projeniz](first-project.md) sayfasındaki gibi `App` adlı bir **Console App** oluşturun. Çözümü `App.slnx` dosyasıdır.

## Sınıf kitaplığı ekleme {#add-a-class-library}

**Projeler** panelinde çözüme sağ tıklayın ve ikinci bir proje, örneğin `Lib` adlı bir **Class Library** eklemek için **Ekle > Yeni Proje...** komutunu seçin. **Ekle > Mevcut Proje...** diskte zaten olan bir projeyi ekler. Bu sayfa için kitaplık IDE dışında oluşturulup `App.slnx` dosyasına eklendi; **Yeni Proje** adımı çalıştırılmadı.

Kitaplığa bir sınıf verin:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Kitaplık, uygulamayla aynı .NET sürümünü veya daha eskisini hedeflemelidir. Daha yenisini hedeflerse derleme `NU1201: Project Lib is not compatible with net10.0` ile durur. Kitaplığın proje dosyasındaki `TargetFramework` değerini uygulamanın sürümüne değiştirin. Konsol uygulaması şablonu, çalışma zamanı yüklüyse .NET 10 sunar, Class Library şablonu ise .NET 11 sunabilir; bu yüzden denetleyin.

## Başvuru ekleme {#add-the-reference}

1. `App` projesine sağ tıklayıp **Başvuru Ekle**'yi seçin veya projeyi seçip **Proje > Başvuru Ekle** komutunu seçin.
2. **Başvuru Ekle - App** penceresinde **Projeler** sekmesi çözümün diğer projelerini listeler. `Lib` onay kutusunu seçin.
3. **Ekle**'yi seçin.

`App.csproj` artık `<ProjectReference Include="../Lib/Lib.csproj" />` satırını içerir. **Gözat** sekmesi bunun yerine diskten bir bütünleştirilmiş kod ekler. Çözümde başka proje yoksa **Projeler** sekmesi bunu söyler.

## Kullanın ve çalıştırın {#use-it-and-run}

`Program.cs` kodunu değiştirin:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

**Derle > Çözümü Derle** komutunu seçin. Derleme önce `Lib`, sonra `App` projesini oluşturur, çünkü `App` ona başvurur. `App` projesini **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** ile çalıştırın. Program `Hello, OpenDevelop!` yazdırır.

## Hangi proje başlar {#which-project-starts}

Çalıştır ve hata ayıkla, başlangıç projesini, burada `App` projesini başlatır. Bir kitaplık başlatılamaz. Başlangıç projesini değiştirmek veya birkaç programı birlikte başlatmak için [Başlangıç projesi](projects.md#the-startup-project) bölümüne bakın.
