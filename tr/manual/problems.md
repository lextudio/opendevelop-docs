# Hatalar ve görevler

İki panel kodunuzdaki sorunları ve açık işleri listeler: derleyicinin bulduğu şeyler için **Hata Listesi**, `TODO` gibi açıklamalar için **Görev Listesi**. Derlemenin kendisi için [Derleme](building.md) sayfasına bakın.

Bu adımlar macOS'ta OpenDevelop 5.9.8 ile [İlk OpenAvalon programınız](../ui-framework/first-program.md) sayfasındaki TipCalculator örneğiyle denendi. Metinde 6.0 denen yerlerde 6.0.0'ın bir test sürümünde yeniden denedim.

## Hata Listesi {#error-list}

![Üç düğmesiyle Hata Listesi paneli](../../manual/images/error-list-pad.png)

Panelin üstünde üç düğme vardır. Her biri kaç girdi olduğunu gösterir: **Hatalar**, **Uyarılar** ve **Messages**. Altındaki tabloda `!` (girdi türü), **Satır**, **Açıklama**, **Dosya** ve **Yol** sütunları vardır.

İki açılır liste listeyi daraltır:

| Açılır liste | Seçenekler |
|---|---|
| **Kapsam** | Entire Solution, Open Documents, Current Project, Current Document |
| **Kaynak** | Build + Live Analysis, Build Only, Live Analysis Only |

Derleme girdileri son derlemeden gelir. Canlı analiz girdileri siz yazarken dil hizmetinden gelir. İkisinin de bildirdiği bir hata bir kez listelenir. 6.0'da süzgeci, açılır listelerden seçerek değil, tek bir derleme hatasıyla IDE'nin otomasyonu aracılığıyla denetledim.

`Tip.cs` dosyasına yanlış bir satır koydum:

```csharp
int broken = "text";
```

Düzenleyici yazarken altını kırmızı çizer. Derlemeden sonra panel 6.0'da "1 Errors, 0 Warnings, 0 Messages" ve tek satır gösterdi: satır ve sütunuyla "Cannot implicitly convert type 'string' to 'int' (CS0029)". 5.9.8'de aynı hata iki kez listelendi, çünkü `dotnet build` her tanılamayı kapanış özetinde yeniden yazdırır ve IDE iki satırı da okudu; 6.0 bir kez listeler. İlk deneme macOS'ta Windows'u hedefleyen bir projeyle yapıldı; orada derleme NETSDK1100 uyarısıyla erken durdu ve derleyiciye ulaşmak için projeye `<EnableWindowsTargeting>true</EnableWindowsTargeting>` ekledim.

Paneli **Görünüm > Hata Listesi** ile açın. Bir girdiye çift tıklamak, [Derleme](building.md#errors-and-output) sayfasındaki gibi koda gider. 6.0'da yukarıdaki hataya çift tıklamak `Tip.cs` dosyasını imleç 7. satır, 18. sütunda olacak şekilde açtı; ilk tıklama yalnızca satırı seçti. Aşağıda gösterildiği gibi Görev Listesi'nde de çalıştı.

## Görev Listesi {#task-list}

![Bir TODO ve bir HACK içeren Görev Listesi paneli](../../manual/images/task-list.png)

**Görev Listesi** paneli bir etiketle başlayan açıklamaları toplar. `Tip.cs` dosyasına şu iki satırı koydum:

```csharp
// TODO: let the user pick a rounding mode
// HACK: fixed tip for now
```

Panel ikisini de satırları (7 ve 8), metinleri ve dosyalarıyla listeledi. Sütunlar `!`, **Satır**, **Açıklama**, **Dosya** ve **Yol**'dur. `TODO` satırına çift tıklamak imleci düzenleyicide 7. satır, 5. sütuna getirdi.

### Etiketler {#tags}

Panelin üstünde her etiket için bir düğme vardır: `TODO`, `HACK`, `FIXME`, `UNDONE` ve `NOTE`. Basılı bir düğme o etiketin açıklamalarını gösterir. `TODO` kapalıyken listede yalnızca `HACK` girdisi kaldı. **Araçlar > Seçenekler** altında etiketlerin kendisi için bir **Görev Listesi** sayfası vardır; [Seçenekler](options.md) sayfasına bakın. O sayfa beş etiketi **Belirteç listesi** içinde, **Ad** kutusu ve **Ekle**, **Değiştir** ve **Kaldır** düğmeleriyle listeler. Kendi etiketinizi eklemek için kutuya yazın ve **Ekle** düğmesine basın. 6.0'da `MYTAG` ekledim ve `// MYTAG: three` açıklaması panelde göründü. IDE'nin otomasyonu aracılığıyla ekledim ve kalıp kalmadığını görmek için IDE'yi yeniden başlatmadım.

### Hangi açıklamalar bulunur {#which-comments-are-found}

6.0'da bu açıklamaları bir C# dosyasında, `.vb` uzantılı bir dosyada, `.txt` uzantılı bir dosyada ve bir XAML dosyasında denedim. Panel geçerli dosyaya ayarlıydı:

| Açıklama | Listelendi mi |
|---|---|
| `// TODO: text` ve `//TODO no space` | Evet |
| Koddan sonra `int a; // TODO: text` | Evet |
| Birkaç boşlukla `//   TODO: text` | Evet |
| Metinsiz `// TODO` | Evet, `TODO` metniyle |
| `var u = "http://x"; // TODO: y` | Evet |
| Küçük harfle `// todo: text` | Hayır |
| `/* TODO: text */` | Hayır |
| `/// <summary>TODO: text</summary>` | Hayır |
| Etiket ortada olan `// not a TODO: text` | Hayır |
| Bir dize içinde `"TODO: text"` | Hayır |
| XAML'de `<!-- TODO: text -->` | Hayır |
| Visual Basic'te `' TODO: text` ve `REM TODO: text` | Evet |
| Visual Basic'te `' HACK: text` | Evet |
| `.txt` dosyasında `// TODO: text` | Evet |

Yani etiket açıklamayı büyük harflerle başlatmalıdır. 5.9.8'de Visual Basic açıklamaları bulunmuyordu ve açıklamadan önceki bir dizede `//` bulunan satır listelenmiyordu; ikisi de 6.0'da çalışıyor. Etiketten önceki sekme yeniden denenmedi.

### Liste her düzenlemeyi izlemez {#the-list-does-not-follow-every-edit}

Bir dosyaya `// TODO: live` ve son bir Enter yazdığımda girdi hemen göründü. Ardından yazmayı geri aldığımda girdi listede kaldı ve metni yanlıştı: eski açıklamayı onu izleyen satırla birleştiren `TODO: liveusing System.ComponentModel;` gösterdi. Dosyalar yeniden tarandığında gitti; bunu bir test komutuyla yaptım. 5.9.8'de bir dosya; açtığınızda, içinde Enter'a bastığınızda ve birkaç başka durumda yeniden taranıyordu; 6.0'da hangi diğer durumların hâlâ geçerli olduğunu denetlemedim. Bu kez dosyayı kaydetme denenmedi. Bir girdi eskiyse dosyayı yeniden açın. 5.9.8'de dosyada Enter'a basmak da çalışıyordu.

### Kapsam {#scope}

Düğmelerin solundaki kutu panelin nereye baktığını söyler. **Çözüm** gösteriyordu. Panel şu kapsamları bilir: çözüm, proje, tüm açık dosyalar, geçerli dosya, ad alanı ve geçerli sınıf. Kapsamı geçerli dosya yapmak, ikisi de açık dosyada olduğundan iki girdiyi de korudu. Bunu bir test komutuyla ayarladım. Listeyi bir tıklamayla açıp bir girdi seçmek testimde kapsamı değiştirmedi; bu yüzden fareyle nasıl davrandığını söyleyemem.
