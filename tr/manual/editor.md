# Kod düzenleme

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Kodu okuyun ve iyileştirin](walkthroughs/improve-code.md).
<!-- /walkthroughs -->

## Tamamlama {#completion}

C# ve Visual Basic dosyalarında ve dil desteği olan diğer dillerde yazarken bir öneri listesi açılır. Daraltmak için yazmaya devam edin, gezinmek için ok tuşlarını kullanın ve seçili girdiyi eklemek için Tab veya Enter tuşuna basın.

![Bir C# dosyasında plants. yazdıktan sonraki öneri listesi](../../manual/images/completion.png)

- Ctrl+Space listeyi kendiniz açar.
- Ctrl+Shift+Space çağırdığınız yöntemin parametrelerini gösterir.

**Araçlar > Seçenekler > Metin Düzenleyicisi > Kod Tamamlama**, listenin ne zaman açılacağına ve hangi tuşların bir girdiyi ekleyeceğine karar verir.

Liste resimdeki gibi daha fazlasını da söyler:

- Bir adın yanında parametrelerini, satırın sonunda da türünü veya ad alanını görürsünüz. Yazdığınız harfler kalındır ve kullanım dışı bir üyenin üstü çizilidir.
- Listenin altındaki düğmeler yalnızca yöntemler veya türler gibi bazı girdi türlerini gösterir. Türünü görmek için bir düğmenin üzerine gelin.
- **İçeri aktarılmamış**, dosyanızın henüz ad alanını kullanmadığı girdileri gösterir veya gizler. OpenDevelop bu seçimi hatırlar.
- `.` veya `(` gibi bir tuş girdiyi yalnızca dilin izin verdiği yerde ekler. Bir lambdanın parametresi gibi yeni bir ad yazdığınız yerde yalnızca Tab ve Enter ekler.
- Dil sunucusu olan dillerde Tab, sunucu destekliyorsa imleçteki sözcüğün tamamını değiştirebilir.

Ne kadarını gördüğünüz dile bağlıdır. Resim Windows'tandır. Düğmeleri ve tuşları henüz denemedim.

## Okurken ipuçları {#hints-while-you-read}

Düzenleyici dilin bildiklerinden daha fazlasını gösterir. Bu, C#'ta ve dil sunucusu sunan her dilde çalışır.

![Satır içi ipuçları, vurgulanmış bir sembol ve kenar boşluğunda katlama işaretleri olan C# kodu](../../manual/images/editor-language.png)

- **Satır içi ipuçları**, satırdaki küçük gri metinlerdir. Bir değerin gittiği parametreyi (`scale:`, `label:`) ve `var` sözcüğünün temsil ettiği türü (`: double`) adlandırır. Yukarıdaki resimdedirler.
- **Vurgulanan geçişler**: imleci bir sembole getirin; dosyadaki diğer kullanımlarına bir arka plan gelir.
- **Parametre yardımı** bir çağrıda virgül yazdığınızda açılır ve bulunduğunuz parametre kalındır. Sürüm notları `(` ile ve Ctrl+Shift+Space ile de açıldığını ve bir yöntemin aşırı yüklemelerini listelediğini söylüyor.

  ![Square.Area için parametre yardımı, ikinci parametre kalın](../../manual/images/parameter-help.png)

- **Katlama** kodun yapısını izler, [Katlama](#folding) bölümüne bakın.

Satır içi ipuçları **Araçlar > Seçenekler > Metin Düzenleyicisi > İşaretçiler ve Cetveller** altındaki **Satır içi parametre ve tür ipuçlarını göster** ile kapatılabilir. Aynı sayfadaki **Sembolleri vurgula** geçişleri kapatır.

## Ampul {#light-bulb}

OpenDevelop imleçteki kodu düzeltebildiğinde veya iyileştirebildiğinde bir ampul gösterir. Önerileri görmek için ona tıklayın. Öneriler Roslyn'den ve projenizin çözümleyicilerinden gelir.

## Gezinme {#moving-around}

| Gidilecek yer | Komut | Kısayol |
|---|---|---|
| Bir satır, tür veya dosya | **Arama > Git** | Ctrl+G |
| Bir sembolün tanımı | **Arama > Tanıma Git** | F12 veya Ctrl+tıklama |
| Bir arabirim üyesinin uygulaması | **Arama > Uygulamaya Git** | Ctrl+F12 |
| Bir değişkenin veya üyenin türü | **Arama > Tür Tanımına Git** | |
| Bir sembolün bütün kullanımları | **Arama > Başvuruları Bul** | Shift+F12 |
| Bir yöntemi çağıran yerler | **Arama > Çağıranları Bul** | |
| Bir yöntemin çağırdığı yöntemler | **Arama > Çağrılan İşlevleri Bul** | |
| Türetilmiş türler ve geçersiz kılmalar | **Arama > Türetilmiş Sembolleri Bul** | F6 |
| Temel türler ve üyeler | **Arama > Temel Sembolleri Bul** | Alt+Home |
| Eşleşen parantez | **Arama > Eşleşen Paranteze Git** | Ctrl+] |
| Sonraki sekme | **Pencere > Sonraki Pencere** | Ctrl+Tab |

**Arama > Git** (Ctrl+G), siz yazdıktan kısa süre sonra çözümün türleri ve yöntemleri gibi sembollerini de listeler. Çağıranlar ve çağrılan yöntemler **Arama Sonuçları** panelinde gösterilir. Uygulamaya Git ve Tür Tanımına Git yere atlar. Birkaç yer olduğunda ne yaptıkları denenmedi.

Büyük bir çözümde **Başvuruları Bul** bir dakika veya daha uzun sürebilir. Durum çubuğu çalıştığını gösterir ve oradaki **İptal** düğmesi onu sonlandırır.

### Bir şeyin ne kadar kullanıldığı {#openlens}

C# ve Visual Basic'te her tür ve üyenin üstündeki bir satır, "3 references" gibi ne kadar kullanıldığını söyler. Bu OpenLens'tir. Yerlerin listesi için ona tıklayın. Sayı, Visual Studio'daki gibi "99+ references" ile biter. Liste yine hepsini içerir, ancak büyük bir çözümde açılması bir dakika veya daha uzun sürebilir; durum çubuğu aramanın çalıştığını gösterir.

Yer imi, geri dönmek istediğiniz bir satırı işaretler. Ctrl+K, Ctrl+K bir yer imi ekler veya kaldırır; Ctrl+K, Ctrl+N ve Ctrl+K, Ctrl+P sonraki ve önceki yer imine gider. **Yer İmleri** paneli hepsini listeler.

## Sürükle ve bırak {#drag-and-drop}

OpenDevelop ile diğer programlar arasında fareyi kullanabilirsiniz:

- Açmak için bir dosyayı düzenleyiciye bırakın.
- Seçili metni başka bir programa veya başka bir programdan düzenleyiciye sürükleyin. Escape sürüklemeyi iptal eder.

Bu, Windows'ta denendi; metni Not Defteri'ne ve geri kopyalama da denendi. macOS ve Linux'ta denemedim.

## Ekleme ve üzerine yazma {#insert-and-overwrite}

Durum çubuğu, yazma metin eklerken **INS**, imleçten sonraki metnin üzerine yazarken **OVR** gösterir. Insert tuşu, Visual Studio'daki gibi ikisi arasında geçiş yapar. Mac klavyelerinde Insert tuşu yoktur. Bunu henüz denemedim.

## Bul ve değiştir {#find-and-replace}

**Arama > Bul** (Ctrl+Shift+F) ve **Arama > Değiştir** (Ctrl+H), seçimi, geçerli belgeyi, tüm açık belgeleri, projeyi veya çözümü arar. Düz metin, joker karakterler ve normal ifadeler kabul eder. **Tümünü Bul** her eşleşmeyi **Arama Sonuçları** panelinde listeler. F3 sonraki eşleşmeye gider.

## Yeniden adlandırma {#rename}

İmleci bir sembole getirin ve **Arama > Yeniden Adlandır** komutunu seçin veya Ctrl+R, Ctrl+R tuşlarına basın. Bu, yalnızca metni karşılaştıran bul ve değiştirden farklı olarak sembolü çözümün her yerinde değiştirir.

OpenDevelop 6.0.2'den itibaren yeni adı düzenleyicide eski adın üzerinde açılan bir kutuya yazarsınız. Kutunun altında **Aşırı yüklemeleri yeniden adlandır** (yöntemler gibi üyelerde gösterilir), **Açıklamaları dahil et** ve **Dizeleri dahil et** seçenekleri vardır; başlangıçta kapalıdırlar. Yeniden adlandırmak için Enter tuşuna basın. İptal etmek için Escape tuşuna basın veya başka bir yere tıklayın. Bir ad kullanılamıyorsa kutu kırmızıya döner, nedeni gösterir ve açık kalır. Önceki sürümler yeni adı bir iletişim kutusunda sorar. `Console` gibi .NET'ten veya bir paketten gelen bir ad yeniden adlandırılamaz; durum çubuğu bunu bildirir.

## Biçimlendirme {#formatting}

**Düzen > Biçim** menüsü kodu girintiler, yeniden biçimlendirir ve açıklama satırı yapar, büyük/küçük harfi değiştirir, satırları sıralar ve sekmeler ile boşluklar arasında dönüştürür. Düzenleyicinin bağlam menüsünde de kodu açıklama satırı yapma, girintileme ve yeniden biçimlendirme komutları vardır.

**Yeniden Biçimlendir** (Ctrl+K, Ctrl+D) proje dosyalarında ve diğer XML dosyalarında da çalışır. Seçimi veya hiçbir şey seçili değilse bütün dosyayı biçimlendirir. Yalnızca işaretleme arasındaki boşlukları değiştirir. İyi biçimlendirilmiş XML olmayan bir dosya olduğu gibi kalır ve Hatalar paneli nedenini söyler. Bütün dosya durumunu Apple silicon işlemcili macOS'ta bir `.xml` dosyasında bağlam menüsünden denedim, ancak bir seçimi, proje dosyasını veya kısayolu denemedim.

Düzenleyici bunu kaydettiğinizde yapabilir. **Araçlar > Seçenekler > Metin Düzenleyicisi > Davranış** altında **Kaydetme** başlığında **Kaydet ve Tümünü Kaydet sırasında belgeyi biçimlendir** seçeneğini seçin. Yanındaki seçenek kaydederken `using` yönergelerini kaldırır ve sıralar. İkisi de başlangıçta kapalıdır. Bir C# dosyasında **Dosya > Kaydet** ile biçimlendirmeyi denedim; `using` seçeneğini denemedim.

### EditorConfig {#editorconfig}

Bir dosyanın klasöründe veya üstündeki bir klasörde `.editorconfig` dosyası varsa düzenleyici şu ayarları ondan alır:

- girinti stili, girinti boyutu ve sekme genişliği;
- kaydettiğinizde `insert_final_newline` ve `trim_trailing_whitespace`.

Dosyadaki bir ayar, **Araçlar > Seçenekler** altındaki aynı ayara üstün gelir. Bir `.editorconfig` dosyasını değiştirdikten sonra **Düzen > Biçim > EditorConfig: Yeniden Yükle** komutunu seçin. **Düzen > Biçim > EditorConfig: Geçerli Ayarları Göster** açık dosyaya neyin uygulandığını gösterir.

## Büyük dosyalar {#large-files}

3.000.000 karakterden büyük bir dosya **Büyük dosya** bildirimiyle açılır. Bildirime göre o dosya için sözdizimi renklendirme, arama, düzenleme ve Ctrl+Space ile tamamlama yine çalışırken anlamsal renklendirme, canlı tanılamalar, OpenLens, satır içi ipuçları, katlama ve yazarken tamamlama kapalıdır. Yalnızca bildirimin göründüğünü ve dosyada sözdizimi renklendirmesi olduğunu denetledim.

## Büyük çözümler {#large-solutions}

Çok projeli bir çözümü açtıktan sonra hataların ve başvuru sayılarının görünmesi, özellikle yavaş bir bilgisayarda, biraz zaman alır. Tamamlama bunları beklemez: OpenDevelop listeyi oluştururken saymayı durdurur. Geliştiriciler bunu Ubuntu'da dört işlemcili bir bilgisayarda OpenDevelop'un kendi çözümüyle denedi: sayım sürerken tamamlama listesi bir iki saniyede geldi ve hatalar 20 saniye içinde gelip gitti.

## Çince, Japonca veya Korece yazma {#typing-chinese-japanese-or-korean}

macOS veya Linux'ta bir giriş yöntemiyle oluşturduğunuz metin, kabul edene kadar altı çizilidir. O zaman tek bir **Geri Al** bütün metni kaldırır. Bunu denemedim.

## Kaydedilmemiş dosyalar {#unsaved-files}

OpenDevelop kapatırken, hiçbir açık çözüme ait olmayan bir dosya dahil, değiştirilen her dosya için sorar. Bunu iki metin dosyasıyla macOS'ta IDE'nin otomasyonu aracılığıyla denedim: iptal IDE'yi açık tuttu, kaydetme iki dosyayı da yazdı.

OpenDevelop ayrıca kaydedilmemiş metni birkaç saniyede bir kopyalar. Bir çökme veya elektrik kesintisinden sonra bir sonraki başlatma onu geri yüklemeyi önerir. OpenDevelop 6.0.2'den itibaren **Geri Yükle**, çözümü veya klasörü de yeniden açar ve ardından metni dosyalarına yerleştirir.

## Katlama {#folding}

Bir bloğu daraltmak için solundaki işarete tıklayın. Ctrl+M, Ctrl+M imleçteki blok için, Ctrl+M, Ctrl+L bütün bloklar için aynısını yapar. **Düzen > Katlama > Yalnızca Tanımları Göster** yöntem gövdelerini daraltır.

## Kod şablonları {#code-templates}

Kod şablonu, bir kod parçasının yerini tutan kısa bir sözcüktür. Sözcüğü yazın ve kodu eklemek için Tab tuşuna basın. **Araçlar > Seçenekler > Kodlama > Kod Şablonları** altında şablonları değiştirebilir ve kendinizinkini ekleyebilirsiniz.

## Görüntüleme seçenekleri {#display-options}

**Araçlar > Seçenekler > Metin Düzenleyicisi** düzenleyicinin sayfalarını içerir:

- **Genel**: satır numaraları, küçük harita, sözcük kaydırma, katlama ve türlerin ve üyelerin üstündeki başvuru sayıları. Küçük harita, sağ kenarda metin ile dikey kaydırma çubuğu arasında bütün dosyayı gösterir. Varsayılan olarak kapalıdır.
- **İşaretçiler ve Cetveller**: boşluklar, sekmeler, geçerli satır, sütun cetveli, vurgulanan semboller ve satır içi ipuçları.
- **Davranış**: sekmeler, girinti ve fare tekerleği.

Yazı tipleri ve renkler için [Yazı tipleri, renkler ve temalar](appearance.md) sayfasına bakın.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta 6.0.0'ın bir test sürümünde, IDE'nin otomasyonu aracılığıyla. Denetimler `tests/check-features.py` içindedir.

Bir C# konsol projesinde:

- yukarıdaki resimdeki üç satır içi ipucu, `area` sözcüğünün vurgulanan kullanımları ve iki sınıfın ve `Main`'in katlanması;
- virgül yazdıktan sonra parametre yardımı (`double Square.Area(int scale, string label)`, etkin parametre `string label`) ve iki aşırı yüklemesi olan bir yöntemin çağrısında `(` yazdıktan sonra ikisini de listeleyen parametre yardımı;
- **Git** içinde `Square` sembolü;
- `IShape.Area`'dan `Square.Area`'ya **Uygulamaya Git**, bir değişkenden sınıfına **Tür Tanımına Git** ve **Çağıranları Bul** (bir yer bulundu);
- `Main` üzerinde **Çağrılan İşlevleri Bul**: iki yer bulundu, `Calc.Add` ve `Calc` oluşturucusu; `Console.WriteLine` listelenmedi;
- küçük harita başlangıçta kapalıydı ve açtıktan sonra göründü.

Bir Visual Basic konsol projesinde: `name.` sonrasında tamamlama, `Chars` dahil 122 girdi listeledi; `name` üzerine gelince `(local variable) name As String` yazdı; ampul bir satırda **Extract method** gibi 7 eylem sundu; `'Len' is not a member of 'String'` derleme hatası da düzenleyicide işaretlendi. Visual Basic'te satır içi ipucu veya vurgulanan kullanım görünmedi.

HTML dil sunucusuyla (`vscode-langservers-extracted`, [HTML IntelliSense](html-intellisense.md) sayfasına bakın): `other.html` ve `x.png` bağlantıları bulundu, katlama çalıştı, bir öğenin iki etiketi de vurgulandı, `div` üzerine gelince öğe açıklandı, **Format Document** sekmelerle girintiledi ve `<` yazınca tamamlama listesi açıldı. Sunucu hızlı düzeltme sunmadı: IDE kod eylemlerini işlemediğini yanıtladı.

Denenmeyenler: Ctrl+Shift+Space, satır içi ipuçlarını ve vurgulamaları kapatma, diğer dil sunucuları, Windows ve Linux. Otomasyonun o kısayola basmanın veya o seçenekleri değiştirmenin yolu yoktur ve pencerelere elle tıklamadım. Ampulün çerçevesi yoktur.
