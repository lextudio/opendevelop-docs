# C# ve F# Interactive

Etkileşimli bir pencere, kodu proje olmadan girdiğiniz anda çalıştırır. Bir ifadeyi veya bir dosyanın birkaç satırını denemek için kullanın. OpenDevelop'ta ikisi de [**Terminal**](terminal.md) panelinde olan **C# Interactive** ve **F# Interactive** vardır.

İkisi de 6.0.0'dan itibaren OpenDevelop'un parçasıdır. Eski sürümlerde C# Interactive yoktur ve F# Interactive'leri .NET Framework'ün `fsi.exe` dosyasını gerektirir; bu yüzden macOS ve Linux'ta çalışmaz.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [C#'ı hemen deneyin](walkthroughs/csharp-interactive.md), [F# öğrenin](walkthroughs/learn-fsharp.md).
<!-- /walkthroughs -->

## Birini açma {#open}

**Görünüm > C# Interactive** veya **Görünüm > F# Interactive** komutunu seçin. **Araçlar > Seçenekler > .NET SDK** altında seçili .NET SDK ile çalışır; [.NET SDK'ları](dotnet-sdks.md) sayfasına bakın. Açık çözümün klasöründe veya açık klasörde çalışır.

Bu kod çalıştırır; bu yüzden klasör Kısıtlı Moddayken başlamaz. [Çalışma alanı güveni](workspace-trust.md) sayfasına bakın.

## Kod girme {#enter-code}

```text
C# Interactive (.NET 11.0.1). #help lists the commands.
> var a = 20;
> a + 1
21
> int F(int x)
. { return x * 2; }
> F(a)
40
```

- C#'ta bir ifadenin değerini görmek için son noktalı virgülü bırakın. Noktalı virgüllü bir satır hiçbir şey göstermez.
- Tanımladıklarınız sonraki girişler için kullanılabilir kalır.
- Tamamlanmamış bir girdi, nokta ile başlayan sonraki satırda devam eder. Tamamlandığında çalışır.
- C# Interactive yeni bir konsol projesinin ad alanlarını bilir; bu yüzden `List<int>` veya `File` için `using` gerekmez.
- F#'ta bir girdiyi `;;` ile bitirin.

## Düzenleyiciden kod gönderme {#send-code}

Bir C# veya F# dosyasında kod seçip **Alt+Enter** tuşlarına basın veya düzenleyicinin sağ tıklama menüsünde ya da **Düzen** menüsünde **C# Interactive'e Gönder** veya **F# Interactive'e Gönder**'i seçin. Mac'te Alt, Option tuşudur.

Seçim yoksa OpenDevelop imlecin satırını gönderir ve imleci sonraki satıra taşır; böylece bir dosyada ilerlemek için tuşa art arda basabilirsiniz. Pencere açık değilse açılır ve klavye düzenleyicide kalır. F# için OpenDevelop `;;` ekler.

C# Interactive projenizi bilmez: projenin kendi türlerine veya paketlerine başvurusu yoktur.

## C# Interactive komutları {#commands}

| Komut veya tuş | Ne yapar |
|---|---|
| `#help` | Komutları listeler ve klasörü ve .NET sürümünü gösterir |
| `#reset` | Her şeyi unutur ve yeniden başlar |
| `#clear` | Ekranı boşaltır |
| `#r "path.dll"` | Başvuru ekler |
| `#load "file.csx"` | Pencerede bir dosya çalıştırır |
| `#exit` | Sonlandırır |
| Tab | Bir adı tamamlar |
| Alt+Up, Alt+Down | Önceki ve sonraki girdiler |
| Ctrl+C | Çalışan kodu durdurur |

Kod Ctrl+C'den sonraki iki saniye içinde durmazsa C# Interactive yeniden başlar ve değişkenleri kaybolur. Sonsuz döngü bunu yapar.

F# Interactive, SDK'nın `dotnet fsi` aracıdır. `#help;;` komutlarını listeler, `#quit;;` onu sonlandırır. Yenisini başlatmak için yeniden kod gönderin.

Kesme noktalarında durmak için bunun yerine dosyada hata ayıklayın: [C# dosya tabanlı uygulamaları](projects.md#file-based-apps) bölümüne bakın.

## Denediklerim {#what-i-tried}

Apple silicon işlemcili macOS'ta .NET SDK 11 ile, 6.0.0'ın bir test sürümüyle: iki pencere, iki dilde satır satır Alt+Enter, bir C# hatası ve bir özel durum, `#help`, sonsuz döngüde Ctrl+C ve `#quit;;` sonrasında F# Interactive'i yeniden başlatma. `#r`, `#load`, `#reset`, tamamlama veya Windows ve Linux'u denemedim.
