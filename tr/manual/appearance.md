# Yazı tipleri, renkler ve temalar

## IDE teması {#theme-of-the-ide}

Pencerelerin ve menülerin temasını **Araçlar > Seçenekler > Genel > IDE Teması** altında seçin: Visual Studio Light, Dark veya Blue.

Pencerenin ve iletişim kutularının başlık çubukları Windows'ta temayı izler. Windows 10'da yalnızca açık veya koyu olurlar. Linux'ta, masaüstü programın seçmesine izin verdiği yerlerde temayı izlerler. Bunu denemedim.

macOS'ta bir iletişim kutusunun başlık çubuğu da temaya göre açık veya koyu olur.

macOS'ta **Araçlar > Seçenekler > Genel > macOS Window** menünün macOS menü çubuğunda olup olmayacağını ve pencerenin yarı saydam olup olmayacağını belirler.

## Sorular ve uyarılar {#message-boxes}

Soru ve uyarı kutuları temayı izler. Evet-hayır sorusunu yanıtlamak için Y veya N tuşuna, örneğin bir hata bildirimi için metni kopyalamak üzere Ctrl+C tuşlarına basın. Escape iptal eder, ancak yalnızca **Evet** ve **Hayır** bulunan bir soru açık kalır. Bunu henüz denemedim.

## Düzenleyici yazı tipi {#editor-font}

Yazı tipini ve boyutunu **Araçlar > Seçenekler > Metin Düzenleyicisi > Genel** altında seçin. Aynı sayfa bitişik harfleri açar. Düzenleyici yazı tipi menüleri ve panelleri değiştirmez.

Varsayılan, OpenDevelop ile birlikte gelen OpenMono'dur; bu yüzden yüklenmesi gerekmez. Terminalin **Araçlar > Seçenekler > Genel > Terminal** altında kendi yazı tipi vardır.

Başka bir yazı tipi kullanmak için önce onu işletim sistemine yükleyin:

- Windows: yazı tipi dosyasının bağlam menüsünden **Install** komutunu seçin.
- macOS: dosyayı Font Book'ta açın.
- Linux: dosyayı `~/.local/share/fonts` klasörüne kopyalayın ve `fc-cache` çalıştırın.

Yazı tipi listede yoksa OpenDevelop'u yeniden başlatın. Eşit aralıklı bir yazı tipi seçin; aksi halde kodun sütunları hizalanmaz. Yazı tipinde bulunmayan Çince veya emoji gibi karakterler başka bir yazı tipiyle gösterilir.

Dikkat

- Windows'ta OpenDevelop ClearType kullanır.
- macOS'ta OpenDevelop düzenleyici, menüler ve panellerdeki küçük metin için Core Text kullanır.
- Linux'ta OpenDevelop FreeType kullanır. Sistemde FreeType kitaplığı yoksa OpenDevelop yerleşik oluşturucuyu kullanır.

## Kodun renkleri {#colors-of-the-code}

**Araçlar > Seçenekler > Metin Düzenleyicisi > Söz Dizimi Teması**, C# dahil renklendirilen her dosyada kodun renklerini belirler. Açık IDE temaları için bir, koyu temalar için bir tema seçersiniz. Düzenleyici IDE ile birlikte aralarında geçiş yapar ve yeni bir seçim hemen uygulanır.

| Hedef | Temalar |
|---|---|
| Açık IDE temaları | AtomOneLight, HighContrastLight, Light, LightPlus (varsayılan), QuietLight, SolarizedLight, VisualStudioLight |
| Koyu IDE teması | Abbys, AtomOneDark, Dark, DarkPlus (varsayılan), DimmedMonokai, Dracula, HighContrastDark, KimbieDark, Monokai, OneDark, Red, SolarizedDark, TomorrowNightBlue, VisualStudioDark |

Tema, dil hizmetinin tanıdığı sınıflar, yöntemler, parametreler ve alanlar gibi adları da renklendirir.

### Kendi söz dizimi temalarınız {#your-own-syntax-themes}

Özel söz dizimi temaları 6.0.0'da yenidir. **Araçlar > Seçenekler > Metin Düzenleyicisi > Özel Söz Dizimi Temaları** sayfasındadır. Her temanın bir adı vardır ve siz silene kadar saklanır. **Söz Dizimi Teması** altında, açık veya koyu tarafta "*ad* (custom)" biçiminde görünür.

Beğendiğiniz bir temanın bazı renklerini değiştirmek için:

1. Temayı **Söz Dizimi Teması** altından seçin.
2. **Özel Söz Dizimi Temaları** sayfasında **Geçerli temayı kopyala...** komutunu seçin ve kopyaya bir ad verin.
3. **Renkleri düzenle...** komutunu seçin. Açıklama, anahtar sözcük veya sınıf adı gibi her öğenin bir rengi (`#RRGGBB`), bir **Kalın** kutusu ve **Sıfırla** düğmesi vardır. Boş bir renk temanın rengini korur.
4. Kopyayı **Söz Dizimi Teması** altından seçin.

Başka bir düzenleyiciden tema almak için **Özel Söz Dizimi Temaları** sayfasında **İçeri aktar...** komutunu seçin ve temaya bir ad verin. Her içeri aktarma yeni bir tema oluşturur. İçeri aktarma şunları alır:

| Dosya | Notlar |
|---|---|
| Visual Studio `.vssettings` | Kodun renkleri. Plain Text'in arka planı açık mı koyu mu olduğuna karar verir. Otomatik ayarlanmış renkler Visual Studio Light veya Dark temasından gelir. |
| Visual Studio `.vstheme` | Yalnızca Metin Düzenleyicisi renkleri. Biçimde kalın yoktur; bu yüzden hiçbir şey kalın değildir. |
| VS Code renk teması `.json` | `type` değeri açık mı koyu mu olduğuna karar verir. Temanın renksiz bıraktığı bir kod türü, düz metin rengini değil Light+ veya Dark+ rengini alır. |

VS Code uzantısı (`.vsix`) okunmaz. Onu açın ve `themes` klasöründeki `.json` dosyasını içeri aktarın. `.tmTheme` dosyası da okunmaz.

**Yeniden Adlandır** ve **Sil** aynı sayfadadır; Sil önce sorar. Kullanımdaki temayı silerseniz düzenleyici LightPlus veya DarkPlus'a döner.

Bu adımlar 6.0.0'ın bir test sürümünde macOS'ta elle değil, IDE'nin otomasyonu aracılığıyla denetlendi. **Renkleri düzenle** penceresinin kendisi açılmadı.

**Araçlar > Seçenekler > Metin Düzenleyicisi > Vurgulama**, kodun çevresindeki renkleri değiştirir: arka plan ve normal metin, seçim, satır numaraları, işaretçiler ve sütun cetveli. İçeri aktarma düğmesi bu renkleri bir Visual Studio `.vssettings` dosyasından alır ve kodun renklerini yok sayar. İçeri aktarma denenmedi.

Bu ayarlar yalnızca renkleri değiştirir. Tamamlama, hatalar ve gezinti bunlara bağlı değildir.

## Bir dosyada renk yoksa {#if-a-file-has-no-colors}

Bir dosyanın dili uzantısından tanınır; bu yüzden önce onu denetleyin. Kısıtlı Moddaki bir çözümde yalnızca temel renklendirme vardır; [İlk projeniz](first-project.md#open-a-project-you-already-have) sayfasına bakın.
