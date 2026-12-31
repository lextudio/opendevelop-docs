# Yer imleri

Yer imi, geri dönmek istediğiniz bir satırı işaretler. **Yer İmleri** paneli hepsini listeler ve düğmeleri birinden diğerine atlar.

Bu adımlar macOS'ta OpenDevelop 5.9.8 ile [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfasındaki TipCalculator örneğiyle denendi. Metinde 6.0 denen yerlerde 6.0.0'ın bir test sürümünde yeniden denedim.

## Yer imi koyma {#set-a-bookmark}

İmleci bir satıra getirin ve Ctrl+M tuşlarına basın veya **Arama > Yer İmi Ekle/Kaldır** komutunu seçin. Satır numarasının solundaki kenar boşluğunda bir yer imi simgesi görünür. Kaldırmak için aynı satırda Ctrl+M tuşlarına yeniden basın.

![Tip.cs dosyasında iki yer imi ve Yer İmleri paneli](../../manual/images/bookmarks.png)

Testte `Tip.cs` dosyasının 10. ve 21. satırlarına Ctrl+M ile yer imi konuldu. Simge 10. satırda göründü ve **Yer İmleri** paneli `Tip.cs @line 10` ile `Tip.cs @line 21` girdilerini listeledi.

## Yer İmleri paneli {#the-bookmarks-pad}

Panel, Pencere menüsünün **Araçlar** öğesinden açılır. Araç çubuğunda soldan sağa beş düğme vardır:

| Düğme | Ne yapar |
|---|---|
| Set/unset bookmark at current line | Ctrl+M ile aynıdır. |
| Önceki yer imine git | İmleci önceki yer imine taşır. |
| Sonraki yer imine git | İmleci sonraki yer imine taşır. |
| Yer imini sil | Seçili yer imini kaldırır. |
| Delete all bookmarks in all buffers | Bütün açık dosyalardaki her yer imini kaldırır. |

İmleç 1. satırdayken **Sonraki yer imine git** onu 10. satıra, ardından 21. satıra taşıdı; **Önceki yer imine git** onu yeniden 10. satıra getirdi. Durum çubuğu satırı gösterdi. **Yer imini sil** seçili yer imini kaldırdı ve diğerini korudu. **Delete all bookmarks in all buffers** listeyi boşalttı. Zaten yer imi olan bir satırda Ctrl+M onu kaldırdı.

6.0'da dosyanın başına üç satır eklediğimde kenar boşluğundaki simge satırıyla birlikte aşağı kaydı. **Yer İmleri** paneli de izledi: 12. ve 21. satırlardaki yer imleri düzenlemeden sonra `@line 15` ve `@line 24` olarak listelendi. 5.9.8'de panel eski satır numaralarını korudu. Testte panel sonraki satırı önce listeledi: `@line 12`'den önce `@line 21` ve `@line 15`'ten önce `@line 24`. Böyle bir düzenlemeden sonra paneldeki bir girdiye çift tıklamak denenmedi.

**Arama** menüsünde aynı komutlar vardır: **Yer İmi Ekle/Kaldır**, **Önceki Yer İmi**, **Sonraki Yer İmi** ve **Tüm Yer İmlerini Temizle**. Menü, önceki ve sonraki yer imi için Ctrl+virgül ve Ctrl+nokta gösterir. 6.0'da, imleç yer imi olan bir satırda ve altında başka bir yer imi varken, bir test aracından tuş vuruşu olarak iki kez Ctrl+nokta ve bir kez Ctrl+virgül gönderdim. İmleç diğer yer imine gitmedi; `.` ve `,` karakterleri dosyaya yazıldı. Test aracı tuşları bir klavyenin gönderdiği gibi göndermeyebileceğinden, tuşların gerçek bir klavyede çalışıp çalışmadığını söyleyemem.
