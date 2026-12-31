# Arama

**Arama > Bul...** (Ctrl+Shift+F), **Dosyalarda Bul** penceresini açar. Çözümünüzün dosyalarında metin arar ve eşleşmeleri **Arama Sonuçları** panelinde gösterir. Bir sembolü yeniden adlandırmak için [Kod düzenleme](editor.md) sayfasına bakın.

Bu adımlar macOS'ta [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfasındaki TipCalculator örneğiyle denendi. Pencere ve seçenekler aşağıda belirtildiği gibi 6.0.0'ın bir test sürümünde yeniden denendi; daha önceki testler 5.9.8'de yapıldı.

## Dosyalarda Bul penceresi {#the-find-in-files-window}

![Dosyalarda Bul penceresi](../../manual/images/find-in-files.png)

| Alan | Ne yapar |
|---|---|
| **Aranan** | Aranacak metin. Liste önceki aramaları hatırlar. |
| **Konum** | Nerede aranacağı: **Geçerli Belge**, **Geçerli Seçim**, **Tüm Açık Belgeler**, **Tüm Proje** veya **Tüm Çözüm**. |
| **Dosya türleri** | Bir dosya adı deseni; başlangıçta `*.*`. |
| **Büyük/küçük harfi eşleştir** | `Percent` ile `percent` arasında ayrım yapar. Onsuz ikisi de eşleşir. |
| **Tüm sözcüğü eşleştir** | Metni yalnızca tam sözcük olarak bulur. |
| **Normal ifadeler kullan** | Metni normal ifade olarak okur. |

**Tümünü Bul** aramayı çalıştırır ve her eşleşmeyi listeler. **Sonrakini Bul**, metin yazana kadar kullanılamaz. 6.0'da `Percent` yazıp **Sonrakini Bul** düğmesine üç kez bastım. Büyük/küçük harfi eşleştir olmadan düzenleyici her seferinde sonraki eşleşmeyi seçti: `Tip.cs` dosyasının 8. satırındaki `percent`, 18. satırındaki `Percent` ve 20. satırındaki `percent`. Pencere bu sırada açık kaldı. Pencereyi kapattıktan sonra bir test aracından bir kez F3 gönderdim; seçim yerinden oynamadı, ancak araç tuşu bir klavyenin gönderdiği gibi göndermeyebilir; bu yüzden F3 ve **Arama > Sonrakini Bul** doğrulanmadı.

**Konum** içindeki adlar OpenDevelop kaynağından gelir; pencere beş girdi gösterdi ve tüm çözümde arama denendi. Seçenekler, aynı aramayı açık dosyalarda çalıştıran bir test komutuyla, ilk satırı `// Percent percent PERCENT PercentX xPercent` olan bir `Words.cs` dosyası bulunan örneğin bir kopyasında denendi:

- **Büyük/küçük harfi eşleştir** olmadan `Percent` araması, `PercentX` ve `xPercent` dahil tüm yazımları buldu. Onunla yalnızca tam yazımı buldu.
- **Tüm sözcüğü eşleştir**, `PercentX` ve `xPercent` sözcüklerini dışarıda bıraktı. **Büyük/küçük harfi eşleştir** de açıkken yalnızca tam olan tam sözcük bulundu.
- **Normal ifadeler kullan** ile `a.b`; `a.b`, `a1b` ve `a+b` ifadelerini buldu. Onsuz yalnızca `a.b`. Eksik parantezli bir desen olan `(`, "Invalid pattern '(' at offset 1. Not enough )'s." hatasını verdi ve sonuç vermedi.
- **Dosya türleri**: 5.9.8'de bu alanın testte hiçbir etkisi yoktu. 6.0'da aynı test komutu, tüm çözüm ve açık dosyalar için çalıştırıldığında `*.*` ve `*.cs;*.xaml` ile `.cs` ve `.xaml` dosyalarında, `*.cs` ile yalnızca `.cs` dosyalarında, `*.xaml` ile yalnızca `.xaml` dosyalarında eşleşme buldu, `*.txt` ile hiçbir şey bulmadı. Ardından aynı desenleri pencerenin kendi **Dosya türleri** alanına yazıp **Tümünü Bul** düğmesine bastım. Arama Sonuçları paneli `*.cs` için 6, `*.xaml` için 2, `*.cs;*.xaml` için 8 eşleşme gösterdi ve `*.txt` için hiç göstermedi.


## Arama Sonuçları paneli {#the-search-results-pad}

**Tümünü Bul** düğmesine basın; pencerenin altında **Arama Sonuçları** paneli açılır.

![Percent eşleşmeleriyle Arama Sonuçları paneli](../../manual/images/search-results.png)

En üst satır neyin arandığını ve kaç dosyada kaç eşleşme olduğunu söyler, örneğin "Occurrences of 'Percent' (8 occurrences in 2 files)". Her eşleşme; ayraç içinde satır ve sütunu, eşleşmenin kalın olduğu satır metni ve dosyayla bir satırdır. **Büyük/küçük harfi eşleştir** olmadan `Percent` araması `percent` sözcüğünü de buldu.

Pencere menüsünün **Araçlar** öğesi Arama Sonuçları panelini listeler (bu sürümde denenmedi). Panelin araç çubuğunun sonundaki oklu iki düğme tüm grupları genişletir ve daraltır. Başındaki arama simgeli iki düğme denenmedi.

## Değiştirme {#replace}

**Arama > Değiştir...** (Ctrl+H), metni değiştirmek için aynı penceredir. Değiştirmeyi, açık düzenleyici metninde aynı işi yapan ve dosyayı kaydetmeyen bir test komutuyla denedim:

- Gruplu bir normal ifade, `foo\((\d+)\)` ifadesini `bar[$1]` ile değiştirmek, `foo(1)` ifadesini `bar[1]`, `foo(22)` ifadesini `bar[22]` yaptı.
- **Büyük/küçük harfi eşleştir** ve **Tüm sözcüğü eşleştir** ile `Percent` yerine `Q` koymak yalnızca tek başına duran tek `Percent` sözcüğünü değiştirdi; `percent`, `PERCENT`, `PercentX` veya `xPercent` sözcüklerini değil.

**Değiştir** ve **Tümünü Değiştir** düğmeleriyle pencerenin kendisi bu sayfa için açılmadı.
