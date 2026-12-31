# Kod renklerini nasıl alır

Bu sayfa düzenleyicideki renklerin nereden geldiğini açıklar. Onları değiştirmek için [Yazı tipleri, renkler ve temalar](appearance.md#colors-of-the-code) bölümüne bakın.

## İki katman {#two-layers}

Bir dosyanın renkleri üst üste iki katmandan gelir.

**Dilbilgisi.** C# dahil rengi olan her dil bir TextMate dilbilgisiyle renklendirilir: VS Code'un kullandığı türden bir dilbilgisi. Dilbilgisi metni okur ve anahtar sözcüklere, dizelere, açıklamalara ve diğer bölümlere türlerini verir. Seçili sözdizimi teması her türü bir renge dönüştürür. Düzenleyici dilbilgisini dosya uzantısına göre seçer; bu yüzden uzantısı bilinmeyen bir dosyada renk yoktur.

**Dil hizmeti.** C# ve bazı başka diller için dil hizmeti dilbilgisinden fazlasını bilir: hangi adın sınıf, yapı, yöntem veya alan olduğunu bilir. Bu adları dilbilgisinin renklerinin üstüne boyar.

Dil hizmeti projeye ve başvurularına gereksinim duyar. Kısıtlı Moddaki bir çözümde çalışmaz; bu yüzden yalnızca dilbilgisinin renkleri kalır; [OpenDevelop bir klasöre güvenip güvenmediğinizi neden sorar](workspace-trust.md) sayfasına bakın.

## Her ayar neyi değiştirir {#what-each-setting-changes}

| Ayar | Değiştirdiği |
|---|---|
| **Metin Düzenleyicisi > Söz Dizimi Teması** | İki katmanın renkleri |
| **Metin Düzenleyicisi > Vurgulama** | Kodun çevresindeki renkler: arka plan, normal metin, seçim, satır numaraları, işaretçiler |
| **Metin Düzenleyicisi > Özel Söz Dizimi Temaları** | Her iki katman için kopyalamayla veya içeri aktarmayla oluşturulan kendi temalarınız |

İki katman da renklerini sözdizimi temasından alır. Sınıf veya parametre gibi bir ad için düzenleyici bulduğu ilk rengi kullanır: özel bir temada o ad türü için ayarlanmış renk, ardından temanın eşleşen kod türü için rengi, sonra sabit bir renk.

## SharpDevelop'tan gelenler {#coming-from-sharpdevelop}

SharpDevelop kodu kendi `.xshd` tanımlarıyla renklendiriyordu. OpenDevelop artık bunları kullanmaz ve `.xshd` dosyalarını okumaz. TextMate dilbilgisi olmayan bir dilin rengi yoktur.
