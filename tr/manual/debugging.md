---
description: OpenDevelop'ta bir .NET programında hata ayıklayın. Kesme noktaları, adımlama, değişkenler, izlemeler, bir işleme ekleme ve başlatma profilleri, kısayollarıyla birlikte.
---

# Hata ayıklama

Bu sayfada küçük bir program kullanılır. Adımları izlemek için [İlk projeniz](first-project.md) sayfasındaki gibi bir konsol uygulaması oluşturun ve `Program.cs` dosyasının içeriğini şununla değiştirin:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [C# öğrenin](walkthroughs/learn-csharp.md), [İlk konsol programınız](walkthroughs/first-console-program.md), [Bir TypeScript programı yazın](walkthroughs/first-node-program.md), [İleri düzey hata ayıklama](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Bir satırda durma {#stop-at-a-line}

1. `total += i;` satırının solundaki kenar boşluğuna tıklayın veya imleci satıra getirip F9 tuşuna basın. Kırmızı bir işaret kesme noktasını gösterir.
2. F5 tuşuna basın. Program başlar ve o satırı çalıştırmadan önce durur.
3. **Yerel Değişkenler** paneline bakın: `total` 0, `i` ise 1 değerindedir.
   ![Program kesme noktasında durmuş, panel değişkenleri gösteriyor](../../manual/images/debugging.png)

4. Satırı çalıştırmak için F10 tuşuna basın. `total` 1 olur.
5. Kesme noktasına yeniden ulaşılana kadar devam etmek için F5 tuşuna, programı sonlandırmak için Shift+F5 tuşlarına basın.

## Komutlar {#commands}

| Yapılacak iş | Komut | Kısayol |
|---|---|---|
| Hata ayıklayıcıda başlatma | **Hata Ayıkla > Çalıştır** | F5 |
| Hata ayıklayıcı olmadan başlatma | **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** | Ctrl+F5 (macOS'ta Alt+F5) |
| Kesme noktası koyma veya kaldırma | **Hata Ayıkla > Kesme Noktası Ekle/Kaldır** | F9 |
| Satırı çalıştırma | **Hata Ayıkla > Üzerinden Adımla** | F10 |
| Satırın çağırdığı yönteme girme | **Hata Ayıkla > İçine Adımla** | F11 |
| Yöntemi tamamlayıp çağıranında durma | **Hata Ayıkla > Dışına Adımla** | Shift+F11 |
| Sonraki kesme noktasına kadar çalıştırma | **Hata Ayıkla > Hata Ayıklamaya Devam Et** | F5 |
| Çalışan programı bulunduğu yerde durdurma | **Hata Ayıkla > Duraklat** | |
| Programı sonlandırma | **Hata Ayıkla > İşlemi Durdur** | Shift+F5 |
| Hata ayıklamayı bitirip programı çalışır durumda bırakma | **Hata Ayıkla > Ayır** | |

Program durmuşken düzenleyicinin bağlam menüsünde **İmlece Kadar Çalıştır** ve **Geçerli Deyimi Ayarla** komutları da bulunur.

6.0.1'den başlayarak Ctrl+F10 (macOS'ta Cmd+F10), hata ayıklarken programı imlecin bulunduğu satıra kadar çalıştırır. Yine 6.0.1'den başlayarak, kendi pencerelerindeki belgeler ve sekme grupları hata ayıklama başladığında veya bittiğinde yerlerinde kalır ve klavye odağı belgeye geri döner.

## Daha fazlasını yapan kesme noktaları {#breakpoints-that-do-more}

Ne zaman duracağını değiştirmek için bir kesme noktasına sağ tıklayın:

- **Koşullu**: yalnızca `i == 2` gibi bir ifade doğruysa durur.
- **Vurulma Sayısı**: yalnızca satıra belirli bir sayıda ulaşıldığında durur. `5`, `>=5` veya her üçüncü sefer için `%3` yazın.
- **Günlük**: durmaz, çıktıya bir ileti yazar.

**Kesme Noktaları** paneli bütün kesme noktalarını listeler. Bir kesme noktasını orada, kaybetmeden devre dışı bırakabilirsiniz.

## Programı inceleme {#look-at-the-program}

Bu paneller **Görünüm > Hata Ayıklama** menüsündedir:

| Panel | Gösterdikleri |
|---|---|
| **Yerel Değişkenler** | Geçerli yöntemin değişkenleri |
| **İzleme** | Girdiğiniz ifadeler |
| **Çağrı Yığını** | Geçerli satıra götüren çağrılar; birine gitmek için ona çift tıklayın |
| **İş Parçacıkları** | Programın iş parçacıkları |
| **Konsol** | Yazdığınız ifadeyi değerlendirir |
| **Yüklenen Modüller** | Yüklenmiş bütünleştirilmiş kodlar |

## F5'in neyi başlatacağını seçme {#choose-what-f5-starts}

F5, **Proje > Başlangıç Projesi Olarak Ata** komutuyla ayarladığınız başlangıç projesini başlatır. Hata Ayıkla araç çubuğundaki listede, projenin `Properties/launchSettings.json` dosyasındaki profiller bulunur; bunlar argümanları, ortam değişkenlerini ve URL'leri ayarlar. Birkaç platformu hedefleyen bir projede hangi platformun çalışacağını da bu liste belirler.

[Çözüm olmadan açtığınız](projects.md#open-a-folder) bir klasörde, `.vscode/launch.json` dosyası aracılığıyla hata ayıklanabilir. Bir `node` yapılandırmasını denedim: araç çubuğundaki **Çalıştır** düğmesi programı `args` değerleriyle başlattı ve program bir kesme noktasında durdu. Bunun için Node.js gerekir. Diğer yapılandırma türleri denenmedi.

## Zaten çalışan bir programda hata ayıklama {#debug-something-that-already-runs}

**Hata Ayıkla > İşleme Ekle** komutu, hata ayıklayıcıyı çalışan bir .NET programına bağlar. **Hata Ayıkla > Yürütülebilir Dosyada Hata Ayıkla** komutu, çözümün parçası olmayan bir programı başlatır. Bir programda zaten hata ayıklarken de bir işleme ekleyebilirsiniz.

Hata ayıklamayı bitirmek için bunlardan birini seçin:

| Komut | Eklendiğiniz program | OpenDevelop'un başlattığı program |
|---|---|---|
| **Hata Ayıkla > İşlemi Durdur** | Çalışmaya devam eder | Sona erer |
| **Hata Ayıkla > Ayır** | Çalışmaya devam eder | Çalışmaya devam eder |

İkisi de hata ayıkladığınız bütün programlara uygulanır. Eklendiğiniz bir program, OpenDevelop'u kapattığınızda da çalışmaya devam eder. İki komutu macOS'ta konsol uygulamalarıyla denedim; Windows'ta veya Linux'ta denemedim. OpenDevelop'u kapatmayı da denemedim.

**Hata Ayıkla > İşleme Yeniden Ekle** komutu son programa yeniden eklenir; program bu arada yeniden başlatılmış olsa bile. Bunu macOS'ta bir konsol uygulamasıyla denedim.

## Birkaç programda hata ayıklama {#debug-several-programs}

Hata ayıklayıcı aynı anda birden çok programda hata ayıklayabilir: örneğin birkaç [başlangıç projesi](projects.md#the-startup-project), bir [Aspire](aspire.md) uygulamasının hizmetleri veya hata ayıklarken eklendiğiniz bir işlem. Bir program durduğunda diğerleri de duraklatılır ve **Devam** hepsini yeniden çalıştırır. Diğerlerinin çalışmaya devam etmesi için **Araçlar > Seçenekler > Hata Ayıklama** sayfasındaki **Programlardan biri durduğunda tümünü duraklat** seçeneğinin işaretini kaldırın. Bu duraklatmayı denemedim.

Hata ayıklayıcı panelleri, **Devam** ve adımlama komutları tek bir programı izler. Bu programı seçmek için Hata Ayıkla araç çubuğundaki işlem listesini kullanın veya **İşlemler** penceresinde programa çift tıklayın. Durmuş bir programa bakarken başka bir program durursa IDE, siz devam ettikten sonra onu gösterir.

**Durdur** hepsinde hata ayıklamayı bitirir. Eklendiğiniz programlar çalışmaya devam eder.

Apple silicon işlemcili macOS'ta, IDE'nin otomasyonu aracılığıyla iki başlangıç projesini ve bir Aspire uygulamasının iki hizmetini denedim: iki program da listelendi, her biri seçilebildi ve **Durdur** onları sonlandırdı. İkinci bir programa da eklendim: **Durdur** başlatılan programı sonlandırdı, eklendiğim program çalışmaya devam etti. Bir programa bakarken başka bir programın durmasını denemedim.

## Bir paketin içine adımlama {#step-into-a-package}

Paket, kaynağının nerede olduğunu kaydediyorsa hata ayıklayıcı bir NuGet paketinin kaynağını SourceLink aracılığıyla açabilir. Kaynak, paketin içine adımladığınızda veya çerçevelerinden birini seçtiğinizde indirilir. Bunu denemedim.

## Kaynağı olmayan kodda hata ayıklama {#decompiled-code}

Kaynak kodu olmayan bir kitaplıkta hata ayıklayabilirsiniz. OpenDevelop kitaplığı C# koduna dönüştürür.

1. Programı duraklatın, örneğin bir kesme noktasında.
2. **Çağrı Yığını** penceresi kitaplıkların çerçevelerini göstermez. Pencerede sağ tıklayın ve **Harici Kodu Göster** seçeneğini belirleyin. Programın durduğu, kaynak koda dönüştürülmüş çerçeve her zaman listededir.
3. Kitaplığın bir çerçevesine çift tıklayın. Kaynak koda dönüştürülmüş dosya, çalışan deyimde açılır.
4. O dosyada kesme noktaları koyun, yerel değişkenlere bakın veya adımlayın.

Sekmede bir kilit ve addan sonra **[kaynağa dönüştürüldü]** ifadesi bulunur; kitaplık da **Projeler** panelinde görünür. Kodu okuyabilir, ancak değiştiremezsiniz. Programı yeniden başlattığınızda da kesme noktalarında durulur. Hata ayıklayıcı kitaplığın özgün sembollerini ve kaynağını bulursa onları gösterir ve kaynak koda dönüştürme yapmaz.

**Yüklenen Modüller** penceresinde bir kitaplığa sağ tıklayıp **Kaynak Koda Dönüştürülmüş Kodu Aç** seçeneğini de belirleyebilirsiniz. [Bütünleştirilmiş kodu kaynağı olmadan okuma](assemblies.md) sayfasına bakın.

**İçine Adımla** komutu, yalnızca **Araçlar > Seçenekler > Hata Ayıklama** sayfasındaki **Adımlama için 'Just My Code' özelliğini kullan** seçeneği kapalıyken bir kitaplığın koduna girer. Bu seçenek varsayılan olarak açıktır ve o durumda **İçine Adımla** kendi kodunuzda kalır. Seçenek kapalıyken hata ayıklayıcı .NET'in küçük yardımcı yöntemlerinde de durur; **Dışına Adımla** sizi geri getirir.

Büyük bir kitaplık ilk kullanımda zaman alır: .NET'in çekirdek kitaplığı benim bilgisayarımda 20-25 saniye, yavaş bir sanal makinede ise iki dakikadan uzun sürdü. Durum çubuğu ilerlemeyi gösterir ve **İptal** işlemi durdurur. Bu durumda kod, siz yeniden hata ayıklamaya başlayana kadar kullanılamaz.

Kod açılmazsa:

- **Araçlar > Seçenekler > Kaynak koda dönüştürücü** sayfasındaki **Hata ayıklarken sembolü olmayan kodu kaynak koda dönüştür** seçeneği kapalı olabilir. Durum çubuğu bunu bildirir.
- Bazı kitaplıklarda hata ayıklama dizini girdisi yoktur ve OpenDevelop bunlar için sembol oluşturamaz. **Çıktı** paneli bunu bildirir.

Bunu .NET kitaplıkları ve Newtonsoft.Json ile macOS'ta ve Linux'ta denedim; geliştiriciler de Windows'ta denedi.

## C# ve C++ kodunda birlikte hata ayıklama {#native-code}

Windows x64'te tek bir hata ayıklama oturumu, bir C# programını ve çağırdığı C++ kitaplıklarını kapsayabilir.

1. C++ kitaplığını hata ayıklama bilgileriyle derleyin ve `.pdb` dosyasını saklayın.
2. C# projesinin seçeneklerini **Proje > Proje Seçenekleri** komutuyla açın. **Hata Ayıkla** sayfasında **Yerel kodda da hata ayıkla (C++, Windows x64)** seçeneğini işaretleyin. Bu seçenek varsayılan olarak kapalıdır.
3. `.cs` ve `.cpp` dosyalarında kesme noktaları koyun ve F5 tuşuna basın.

**Çağrı Yığını** penceresi artık iki dilin çağrılarını tek bir listede gösterir. C++ işlevlerinin yerel değişkenleri ve parametreleri yapılarıyla birlikte gösterilir; **İçine Adımla**, **Üzerinden Adımla** ve **Dışına Adımla** komutları C# kodundan C++ koduna geçer ve geri döner.

Bu seçenek, projenin `EnableUnmanagedDebugging` özelliğidir. Yalnızca bir başlatma profili için açmak istiyorsanız `Properties/launchSettings.json` dosyasına şunu yazın:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Yapmadıkları:

- Yalnızca Windows x64'te çalışır. Diğer sistemlerde yalnızca C# kodunda hata ayıklanır.
- F5 ile başlattığınız programlar içindir, **İşleme Ekle** komutu için değildir.
- C++ değişkenlerinin değerlerine bakabilirsiniz, ancak bunları değiştiremezsiniz. Bir izlemede yalnızca değişkenlerin, üyelerin ve öğelerin adı kullanılabilir, örneğin `a.b->c[1]`.
- C++ kodundaki bir kesme noktasının koşulu olamaz.
- Hot Reload kapalıdır. **Hata Ayıkla** çıktısı bunu bildirir.
- Hata ayıklamayı durdurduğunuzda program sona erer. Programdan ayrılıp onu çalışır durumda bırakamazsınız.
- Sembolleri olmayan C++ kodunun, içinde durulabilecek bir kaynağı yoktur.

`/clr` ile derlenen C++/CLI kitaplıkları bu seçeneği gerektirmez: yönetilen kodlarında C# gibi hata ayıklanır.

Geliştiriciler bunu Windows x64'te, IDE'de, 6.0.0'ın bir test sürümüyle ve onunla birlikte gelen hata ayıklayıcıyla denedi. Ben denemedim.

C++ kitaplığını OpenDevelop'ta açıp derlemek de istiyorsanız [C++ projeleri](cpp-projects.md) sayfasına bakın.

## Kodu program çalışırken değiştirme {#change-code-while-it-runs}

Projenin türü destekliyorsa **Hata Ayıkla > Hot Reload'u Başlat** komutu programı Hot Reload ile başlatır. Kodu düzenleyin, ardından **Hata Ayıkla > Hot Reload Değişikliklerini Uygula** komutunu seçin. **Araçlar > Seçenekler > Hata Ayıklama > Genel** sayfasında, değişikliklerin her kaydettiğinizde uygulanmasını sağlayabilirsiniz. [C++ kodunda da hata ayıklarken](#native-code) Hot Reload kapalıdır.

Program `DOTNET_MODIFIABLE_ASSEMBLIES=debug` ortam değişkeniyle başlatıldıysa ve projenizin çıktı klasöründeki derlemeyse, C# Hot Reload **Hata Ayıkla > İşleme Ekle** komutundan sonra da çalışır. Bunu macOS'ta bir konsol uygulamasıyla denedim: kaydedilmemiş bir değişiklik uygulandı. Linux'ta çalıştırılmadı. Program düzenlemeleri kabul edemiyorsa, örneğin değişken eksik olduğu için, **Hata Ayıkla** çıktısında “No Hot Reload:” ile başlayan ve nedeni belirten bir satır bulunur. Kapsayıcılar için [Container Manager](extra-addins.md#container-manager) bölümüne bakın.

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Diğer pencereler ve komutlar {#more-debugger-windows}

Bu bölümü 6.0.0'ın bir test sürümünde, Apple silicon işlemcili macOS'ta, küçük bir konsol uygulamasıyla ve IDE'nin otomasyonu aracılığıyla denedim. Denemediklerimi belirttim. Projenin bu özelliklerle ilgili kendi testleri Windows'ta ve macOS'ta çalışır. Linux'ta yalnızca temel hata ayıklama denetlenir.

**Diğer pencereler.** **Otomatikler**, **Paralel Yığınlar**, **Bellek**, **Yazmaçlar** ve **Ayrıştırılmış Kod** yenidir. **Hızlı İzleme** (Shift+F9) bir ifadeyi değerlendirir ve siz adımlarken onu izler. **İş Parçacıkları** penceresinde iş parçacıklarını dondurabilir, aralarında geçiş yapabilir ve yeniden bulmak istediklerinize bayrak koyabilirsiniz; bayrakları denemedim.

- **Görevler**, programın tamamlanmamış görevlerini listeler: bir `await` üzerinde bekleyen `async` yöntemleri ve bir iş parçacığının çalıştırdığı görevler. **Paralel Yığınlar** penceresinin üstündeki liste, iş parçacıkları ile görevler arasında geçiş yapar.
- **Paralel İzleme**, ifadelerinizin değerlerini geçerli yöntemin her çağrısında, bütün iş parçacıklarında gösterir.
- **Yığın İzleme Gezgini**, örneğin bir günlükten yapıştırdığınız yığın izlemesini alır. Açık çözümdeki koduna gitmek için bir satıra çift tıklayın. Başka bir bilgisayardan gelen yol, dosyanın adına göre eşleştirilir.
- **Canlı Görsel Ağaç** ve **Canlı Özellik Gezgini**, çalışan bir WPF programının öğelerini ve özelliklerini gösterir. Programı Hot Reload ile başlatın. **Öğe seç**, ağaçta bulmak istediğiniz öğeye programda tıklamanızı sağlar; yerel bir değeri orada değiştirebilirsiniz. Program duraklatılmışken bu pencereler yeni bir şey göstermez. Bu ikisini denemedim.

  6.0.1'den itibaren, çalışan programın başlık çubuğundaki Hot Reload rozetinin üzerine geldiğinizde bunlar için iki düğme görünür. **Canlı Görsel Ağaç** IDE'yi o pencereyle birlikte öne getirir, **Öğe seç** ise bir öğe seçmeyi başlatır veya bitirir.

**Yazmaçlar** penceresinde vektör yazmaçları ve kayan nokta denetim yazmaçları da vardır: ARM64'te `V0` ile `V31` arası, x64'te `XMM0` ile `XMM15` arası. 32 bit x86 programında bunlar yoktur. Yalnızca çağrı yığınının en üst çerçevesi seçiliyken görünürler. Bir vektör yazmacının ipucu, yazmacı double, float ve tamsayı değerleri olarak okur. `V0` ile `V31` arasını Apple silicon işlemcili macOS'ta gördüm; x64 denenmedi.

**Terminalde konsol programları.** Hata ayıkladığınız bir konsol programı, girdisini yazabileceğiniz **Terminal** panelinde çalışır. Panel, siz hata ayıklarken ve program sona erdikten sonra önde kalır. Çıktının bunun yerine **Hata Ayıkla** çıktısında görünmesi için **Araçlar > Seçenekler > Hata Ayıklama** sayfasında **Konsol programlarını girdilerini alan Terminal penceresinde çalıştır** seçeneğini kapatın. Program başlatılamadıysa bunun yerine **Hata Ayıkla** çıktısı, nedeniyle birlikte öne gelir. Başlatılamayan bir programı denemedim.

macOS ve Linux'ta hata ayıklayıcı olmadan başlattığınız (Ctrl+F5, macOS'ta Alt+F5) bir konsol programı da aynı seçeneğe göre **Terminal** panelinde çalışır. Windows'ta kendi konsol penceresini korur. Böyle bir program için **İşlemi Durdur** (Shift+F5) kullanılamaz: sekmesinde Ctrl+C tuşlarına basın veya sekmeyi kapatın.

**Bir değeri değiştirme.** **Yerel Değişkenler** penceresinde bir yerel değişkene yeni bir değer verin. Genişletilmiş bir değerin üyelerini ve dizi öğelerini de orada değiştirebilirsiniz. Bunları **İzleme** ve **Hızlı İzleme** pencerelerinde ve ipucunda değiştirmek denenmedi.

**Bir değeri bulma.** **Yerel Değişkenler**, **Otomatikler** ve **İzleme** pencerelerinde bir ad, değer veya tür arayan bir arama çubuğu vardır; genişletilmiş değerlerin içinde de arar. Çubuk, siz isteyene kadar gizlidir: panelde Ctrl+F (macOS'ta Cmd+F) tuşlarına basın veya satırların yanında sağ tıklayınca açılan menüde **Bul** komutunu seçin. Escape çubuğu kapatır ve bütün değerleri yeniden gösterir. Bir değerin bağlam menüsündeki **Değerleri Onaltılık Göster** seçeneği, bütün sayıların gösterimini değiştirir.

**Koleksiyonlar.** Bir listenin veya dizinin görselleştiricisi, her öğe için bir satır ve öğelerin her üyesi için bir sütun gösterir. Satırları filtreleyip sıralayabilir ve bir CSV dosyasına aktarabilirsiniz. Bunu denemedim.

**Daha fazlasını yapan kesme noktaları.** Bir kesme noktasına sağ tıklayarak onu **Geçici** yapabilirsiniz; böylece programı bir kez durdurduktan sonra kaldırılır. **Filtre** ile bir iş parçacığı veya işlemle sınırlayabilir, **Şunu bekle** ile başka bir kesme noktasını beklemesini sağlayabilirsiniz. Kesme noktalarını **Kesme Noktaları** penceresinde gruplandırmak için onlara etiket verin (**Etiketler**). Bir grubun onay kutusu, gruptaki bütün kesme noktalarını açar veya kapatır. **Kesme Noktalarını Dışarı Aktar** ve **Kesme Noktalarını İçeri Aktar** komutları bunları bir dosyaya kaydeder ve geri okur. **Filtre** ve **Şunu bekle** seçeneklerini denemedim.

**Programda ilerleme.** **İmlece Kadar Çalıştırmaya Zorla** komutu imlecin bulunduğu satıra gider ve yoldaki kesme noktalarını yok sayar. **Sonraki Deyimi Göster** komutu, başka kodlara baktıktan sonra sıradaki çalışacak deyime geri döner. **Hata Ayıkla** araç çubuğu, program duraklatılmışken iş parçacıklarını ve yığın çerçevelerini listeler. Bu üçünden yalnızca ilkini denedim.

**İkinci bir örnek.** Bir projenin bağlam menüsündeki **Hata Ayıkla > Yeni Örnek Başlat** komutu, projeyi zaten hata ayıkladığınız programların yanında yeniden başlatır.

**Kaynak üreteçleri.** `DebugRoslynComponent` başlatma profili olan bir üreteç veya çözümleyici projesi F5 ile başlar ve içindeki kesme noktalarında durulur. Bunu denemedim.

**Kesme noktaları ve adımlama.** İşlev kesme noktası, bir yöntemde adına göre durur: **Hata Ayıkla > Yeni İşlev Kesme Noktası**. Anlık görüntü noktası, değişkenleri programı durdurmadan **Anlık Görüntüler** penceresine kaydeder. **Hata Ayıkla > Belirli Çağrının İçine Adımla** komutu satırdaki çağrıları listeler ve içine adımlanacak çağrıyı siz seçersiniz. **Run to Click**, program duraklatılmışken satırın yanında bir ok gösterir; oka tıkladığınızda program o satıra kadar çalışır. Adımlarken diğer iş parçacıklarını askıda tutan seçenek denenmedi.

**Düzenleyicide.** Program duraklatılmışken değişkenlerin değerleri, onları kullanan satırların sonunda küçük renkli balonlarda görünür: mavi-gri bir değer, turuncu son duruştan bu yana değişmiş bir değer, açık yeşil ise bir adımın süresi içindir. Düzenleyicinin genişliğine sığmayan bir değer kısaltılır veya gösterilmez; bu yüzden daha geniş bir düzenleyici daha fazlasını gösterir. Değerleri kapatmak için **Araçlar > Seçenekler > Hata Ayıklama** sayfasında **Hata ayıklarken değişken değerlerini satır sonlarında göster** seçeneğinin işaretini kaldırın.

PerfTips bir adımın ne kadar sürdüğünü gösterir; bir veri ipucu da satırına sabitlenebilir. JSON dizelerinin, onları ağaç olarak gösteren bir görselleştiricisi vardır. HTML ve resim görselleştiricileri denenmedi.

**Özel Durumlar.** Bir istisna programı durdurduğunda, istem yerine satırın altındaki bir kart istisnanın türünü ve iletisini gösterir.

**Kitaplıklar.** Hata ayıklayıcı, bir kitaplığın özgün sembollerini sembol klasörlerinizde ve, bunu açtığınızda, sembol sunucularında arar. [Kaynak koda dönüştürmeye](#decompiled-code) başvurmadan önce özgün kaynağı gösterir. Bunu Newtonsoft.Json ile denedim. Bir PDB dosyasına eklenmiş kaynak da gösterilir; bu denenmedi.

**Bellek dökümleri.** **Hata Ayıkla > Bellek Dökümünde Hata Ayıkla** komutu bir döküm dosyasını açar; böylece iş parçacıklarını, yığınlarını ve değişkenlerini okuyabilirsiniz. Döküm, IDE ile aynı işletim sisteminden ve mimariden gelmelidir. Bir program çöktüğünde .NET çalışma zamanının yazdığı bir dökümü (`DOTNET_DbgEnableMiniDump=1`) ve bir kesme noktasında **Hata Ayıkla > Dökümü Farklı Kaydet** komutuyla kaydettiğim bir dökümü açtım.

**Just My Code.** **Araçlar > Seçenekler > Hata Ayıklama** sayfasındaki bu seçenek başlangıçta açıktır. Seçenek kapalıyken **İçine Adımla** komutu [kitaplıkların içine](#decompiled-code) girer.

## Bir kesme noktasında durulmuyorsa {#if-a-breakpoint-is-not-hit}

- Debug yapılandırmasını derleyin. Release kodu iyileştirilmiştir; bu yüzden bir satır artık tek başına var olmayabilir.
- Kod son derlemeden sonra değiştiyse yeniden derleyin.
