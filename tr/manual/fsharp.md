---
description: OpenDevelop'ta F#. Tamamlama, dosyaların sırası, C# başvuruları, F# Interactive, betikler, testler ve hata ayıklama ile nelerin çalışmadığı.
---

# F# projeleri

OpenDevelop F# projelerini açar, düzenler, derler, çalıştırır ve hatalarını ayıklar. F# desteği onunla birlikte gelir ve yalnızca .NET SDK gerektirir. Bu sayfa neyin çalışıp neyin çalışmadığını anlatır.

| Bölüm | Destek |
|---|---|
| Projeler ve [şablonlar](#create-a-project) | Evet |
| [Dosyaların sırası](#file-order) | Evet, **Projeler** panelinde gösterilir ve değiştirilir |
| [Tamamlama, hatalar, gezinti, yeniden adlandırma](#edit-code) | Evet |
| [C# projelerine başvurular](#use-a-csharp-project) | Evet. Düzenleyici C# kodundaki değişiklikleri derlemeden sonra görür |
| [Biçimlendirme](#format-code) | Sizin yüklediğiniz Fantomas ile |
| [F# Interactive](#interactive) | Evet |
| [Betikler (`.fsx`)](#scripts) | Kısmen: diğer F# dosyaları gibi düzenlenir ve F# Interactive'e gönderilir. F5 onları çalıştırmaz |
| [Birim testleri](#test) | Evet, Microsoft.Testing.Platform ile |
| [Hata ayıklama](#debug) | Evet. İfadeler C# ile, [F#'ın üç işleciyle](#expressions) yazılır |
| [WPF pencereleri](vb-fsharp-desktop.md#events-in-an-f-window) | Evet, tasarımcıyla |
| Windows Forms tasarımcısı | Hayır. Formu kodla yazın |
| Diğer paketlerin [çözümleyicileri](#analyzers) | Düzenleyicide yok |
| [Tür sağlayıcıları](#type-providers) | Gerçek biriyle denenmedi |
| F# kodunda Çalışırken Yeniden Yükleme | Hayır |

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [F# öğrenin](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Proje oluşturma {#create-a-project}

**Dosya > Yeni > Çözüm** komutunu seçin ve dil kutusunu F# yapın. Liste .NET SDK'dan gelir. SDK 11'de F# için şu şablonlar vardır: **Console App**, **Class Library**, **Worker Service**, **ASP.NET Core Empty**, **ASP.NET Core Web API**, **ASP.NET Core Web App (Model-View-Controller)** ile xUnit, NUnit ve MSTest test projeleri. OpenAvalon bir [WPF ve Windows Forms uygulaması](vb-fsharp-desktop.md#templates) ekler.

Proje seçeneklerinin **Compiling** sayfasında F# derleyicisinin ayarları vardır; [Derleme](building.md#project-options) sayfasına bakın.

## Dosyaların sırası {#file-order}

F#, bir projenin dosyalarını proje dosyasındaki sırayla derler. Bir dosya yalnızca üstündeki dosyalarda olanları kullanabilir.

- **Projeler** paneli dosyaları bu sırayla listeler.
- Sırayı değiştirmek için bir dosyaya sağ tıklayın ve **Yukarıya Taşı** veya **Aşağıya Taşı**'yı seçin. Dosya komşusunun, komşu bir klasörse bütün klasörün önüne geçer. Klasördeki bir dosya klasörde kalır.
- Bir dosya oluşturmak için projeye sağ tıklayın ve **Ekle > Yeni Öğe**, ardından **F# Source File (.fs)** veya **F# Script (.fsx)** seçin.
- Yeni dosya klasöründeki diğer dosyaların üstüne gelir. Onlardan birine gereksinimi varsa aşağı taşıyın.

Başka bir dosyadaki bir ad "not defined" ise önce sıraya bakın. Düzenleyici yeniden başlatmadan yeni sırayı izler.

## Kod düzenleme {#edit-code}

| Çalışan | Notlar |
|---|---|
| Tamamlama ve parametre yardımı | C# projelerinin ve paketlerin türleri için de. Kendiliğinden açılan bir listede Space ve Enter, siz bir harf yazana kadar hiçbir şey almaz; Tab alır |
| Yazarken hatalar ve uyarılar | |
| Üzerine gelme | Bir adın türü, belgeleri ve bütünleştirilmiş kodu |
| Tanıma, türe veya uygulamaya gitme | FSharp.Core içine de |
| Başvuruları bulma, vurgulama, yeniden adlandırma | F# projesinin bütün dosyalarında |
| Bir işlevi çağıranlar | |
| Satırda türler, örneğin bir adın ardından `: float` | [Satır içi ipuçları](editor.md#hints-while-you-read) |
| Katlama ve `#if` ile dışarıda bırakılan soluk kod | |
| Kullanılmayan `open` satırları ve kullanılmayan adlar gri | |
| Ampul | `StringBuilder` için `open System.Text` gibi bilinmeyen bir ad için `open` satırını ekler veya adı benzer bir adla değiştirir. Bir `match` ifadesinin eksik durumlarını, bir kaydın eksik alanlarını ve bir arabirimin üyelerini ekler. Gereksiz parantezleri kaldırır |
| Enter | `=`, `->`, `then`, `do` veya açma parantezi ile biten bir satırdan sonra sonraki satır bir adım daha sağdan başlar |

**Temel Sembolleri Bul** ve **Türetilmiş Sembolleri Bul** çalışmaz.

Düzenleyicinin F# bilgisi, OpenDevelop'un içerdiği bir dil sunucusundan, FsAutoComplete'ten gelir. Klasör [Kısıtlı Modda](workspace-trust.md) iken başlamaz.

## C# projesi kullanma {#use-a-csharp-project}

Bir F# projesi bir C# projesine başvurabilir. Bir F# dosyasında tamamlama, üzerine gelme, parametre yardımı ve hatalar C# türlerini bilir. Böyle bir tür veya üyede **Tanıma Git** çözümünüzün C# dosyasını açar; aynısı bir Visual Basic projesi için de çalışır. **İçine Adımla** da F#'tan C# dosyasına gider.

**C# kodunu değiştirdikten sonra derleyin.** Düzenleyici C# projesinin derlenmiş kitaplığını okur. Yeni bir C# yöntemi, siz derleyene kadar F# dosyasında "not defined" olur.

## Kod biçimlendirme {#format-code}

**Düzen > Biçim > Yeniden Biçimlendir** (Ctrl+K, Ctrl+D), F#'ın biçimlendiricisi olan [Fantomas](https://fsprojects.github.io/fantomas/) gerektirir. O olmadan hiçbir şey değişmez ve bir ileti onu yüklemeyi önerir. Bir çözüm için çözüm klasöründe kendiniz de yükleyebilirsiniz:

```bash
dotnet new tool-manifest
```

```bash
dotnet tool install fantomas
```

Her çözümde bulunması için bunun yerine `dotnet tool install --global fantomas` kullanın. İlk yolu denedim, ikincisini ve iletinin düğmelerini denemedim.

## F# Interactive {#interactive}

**Görünüm > F# Interactive**, **Terminal** panelinde `dotnet fsi` açar. Bir F# dosyasında kod seçin ve orada çalıştırmak için Alt+Enter tuşlarına basın. Ayrıntılar [C# ve F# Interactive](interactive.md) sayfasındadır.

F# Interactive projenizi bilmez. Önce gerekenleri yükleyin:

```fsharp
#r "bin/Debug/net11.0/MyLibrary.dll";;
#load "Shapes.fs";;
```

## Betikler {#scripts}

Bir `.fsx` dosyasında proje dışında da tamamlama, üzerine gelme ve hata işaretleri vardır ve Alt+Enter satırlarını F# Interactive'e gönderir. F5 onu başlatmaz: **Hata Listesi** paneli tek dosyaların desteklenmediğini söyler. Bütün betiği çalıştırmak için **Terminal** panelini kullanın:

```bash
dotnet fsi script.fsx
```

Bir betikte kesme noktasında duramazsınız. Bunun için kodu bir konsol projesine koyun. C#'ta burada daha fazlası vardır: [C# dosya tabanlı uygulamaları](projects.md#file-based-apps) bölümüne bakın.

## Test {#test}

Test projesi [Microsoft.Testing.Platform](unit-testing.md#microsoft-testing-platform) kullanıyorsa **Birim Testleri** paneli C# ile olduğu gibi F# ile de çalışır. Yeni bir proje için **xUnit Test Project** seçin ve seçeneklerinde xUnit **v3**'ü belirleyin. Testler bir modülün işlevleri veya bir sınıfın üyeleridir ve panel bunun gibi adları yazdığınız şekilde gösterir:

```fsharp
module Samples

open Xunit

[<Fact>]
let ``adds two numbers`` () = Assert.Equal(3, 1 + 2)
```

Modüle projeden başka bir ad verin. xUnit v3 ile `Tests` adlı bir projedeki `Tests` adlı modül derlemeyi FS0247 hatasıyla durdurur.

## Hata ayıklama {#debug}

[Hata ayıklama](debugging.md) C#'taki gibi çalışır: kesme noktaları, işlev kesme noktaları, günlük iletileri, adımlar, çağrı yığını, bir değişkeni değiştirme ve özel durumlar. Yerel değişkenler F# değerlerini F#'ın yazdığı gibi gösterir, örneğin:

| Değer | Gösterilen |
|---|---|
| Bir kayıt | `{ Name = "Ada" Age = 36 }`, altında alanlarıyla |
| Bir birleşimin durumu | `Circle 1.0` |
| Bir seçenek | `Some(Circle 1.0)` |
| Bir liste | `Length = 2` |

Bir işlevden dışarı adımladıktan sonra döndürdüğü değeri de görürsünüz.

### İfadeleri C# ile yazın {#expressions}

**İzleme**, **Hızlı İzleme**, **Konsol** ve kesme noktası koşulları F# değil C# okur. Program F# kodunda duraklatılmışken üç işleç F#'ınkidir:

| İşleç | Anlamı |
|---|---|
| `n = 2` | F#'taki gibi karşılaştırır. `n == 2` de çalışır |
| `n <> 2` | Eşit değil. `n != 2` de çalışır |
| `n <- 2` | `n` değişkenine 2 değerini verir |

Diğer her şeyi C# ile yazın:

| F# yerine | Yazın |
|---|---|
| `not list.IsEmpty` | `!list.IsEmpty` |
| `list.[0]` | `list[0]` |
| `List.length list` veya <code>list &#124;> List.length</code> | `list.Length` |
| `Shapes.area shape` | `Shapes.area(shape)` |
| `if a then b else c` | `a ? b : c` |
| `Greeter().Greet("x")` | `new Greeter().Greet("x")` |

### Diğer sınırlar {#debug-limits}

- Bir `async` bloğunda yalnızca bloğun geri kalanının hâlâ kullandığı değerleri görürsünüz. Bir `task` bloğunda **Yerel Değişkenler** içinde `this` altına bakın veya adı **İzleme**'ye girin.
- C#'ta program duraklatılmışken her satırın sonunda bulunan değerler F#'ta yoktur.

## Çözümleyiciler {#analyzers}

Düzenleyici gereksiz parantezleri ve `#if` ile dışarıda bırakılan kodu işaretler. FSharp.Analyzers SDK ile yapılanlar gibi paketlerden F# çözümleyicileri yüklemez ve kendi denetimlerinden daha fazlasını açma seçeneği yoktur. `fsharp-analyzers` aracını yine de **Terminal** panelinde veya derlemenizde çalıştırabilirsiniz; denemedim.

## Tür sağlayıcıları {#type-providers}

Hem derleyici hem de dil sunucusu, bir projenin başvurduğu tür sağlayıcısını yükler. FSharp.Data gibi gerçek bir tanesini denemedim; bu yüzden tamamlamanın onunla ne kadar iyi çalıştığını söyleyemem. Tür sağlayıcısı siz düzenlerken paketin kodunu çalıştırır. Böyle bir projeyi yalnızca ona [güveniyorsanız](workspace-trust.md) açın.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta .NET SDK 11 ile, 6.0.0'ın bir test sürümünün dil sunucusu ve hata ayıklayıcısıyla, ancak IDE penceresinin dışında: üç dosyalı bir konsol uygulaması ve bir C# kitaplığıyla bu sayfanın bütün düzenleme, C# projesi, biçimlendirme, hata ayıklama ve ifade bölümleri ile bir xUnit v3 test projesi çalıştırması. Projenin kendi testleri dosyaların sırasını, testlerin adlarını, F#'tan C# ve Visual Basic dosyalarına giden yolu, tamamlama listesinin bir girdisini alan tuşları ve .NET 10 ile 11'de F# Interactive'e kod göndermeyi kapsar.

Ubuntu'da IDE penceresinde klavye ve fareyle: bir projede ve bir betikte tamamlama, üzerine gelme, ipuçları ve hata işaretleri, ampulden `open` satırı, F#'ta ve bir C# dosyasına **Tanıma Git**, başvuruları bulma, yeniden adlandırma, bir dosyayı taşıma, Fantomas iletisi, F# Interactive'e bir satır gönderme, bir kesme noktası, yerel değişkenler, **İzleme**'de karşılaştırmalar, C#'a adımlama ve hata ayıklayıcıyla da xUnit v3 testlerinin çalıştırılması. Ampulün diğer girdileri, **Ekle > Yeni Öğe**'den gelen dosyalar, gri adlar, Enter'dan sonraki fazladan adım ve `<-` macOS'taki çalıştırmadan daha yenidir ve pencerede denenmedi. Testler son ikisini kapsar.
