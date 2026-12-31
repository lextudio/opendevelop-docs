# Git

OpenDevelop dosyalarınızın Git durumunu gösterir. Bir depo için iki görünümü de vardır:

- **[Git Değişiklikleri](#stage-and-commit)** değişikliklerinizi hazırlar ve commit eder.
- **[Git Workbench](#git-workbench)** bütün commit'lerin grafiğini gösterir ve dallar, etiketler ve stash girdileriyle çalışır.

Bilgisayarınızın `git` programını, ayarlarınız, oturum açma bilgileriniz ve kancalarınızla kullanırlar. OpenDevelop onu bulamazsa [yolunu ayarlayın](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Git ile sürümleri saklayın](walkthroughs/use-git.md), [Git'te dalları birleştirin](walkthroughs/git-branches.md), [GitHub ile çalışın](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Projeler panelinin gösterdikleri {#what-the-projects-pad-shows}

Bir çözümün klasörü bir Git deposu olduğunda, değiştirdiğiniz bir dosyanın **Projeler** panelindeki simgesinde küçük bir işaret bulunur.

![Projeler panelinde işaretlenmiş değiştirilmiş bir dosya](../../manual/images/git.png)

## Düzenleyicide değiştirilen satırlar {#changed-lines-in-the-editor}

Git'in izlediği bir dosyada kodun solundaki kenar boşluğunda bir çubuk, son commit'ten farklı olan satırları işaretler:

| Renk | Anlamı |
|---|---|
| Yeşil | Eklediğiniz satırlar |
| Mavi | Değiştirdiğiniz satırlar ve kaldırdığınız satırların üstündeki satır |
| Sarı | Dosyayı son kaydetmenizden bu yana değiştirdiğiniz satırlar |

Değiştirilmiş bir satırın yanına eklenen satır, değişikliğin parçası olarak mavi işaretlenir. Çubuklar açık çözümde olmayan bir dosyada da görünür.

Bir çubuğun üzerine gelmek o satırların commit edilmiş sürümünü açılır pencerede göstermek içindir; bu denenmedi.

## Komutlar {#commands}

**Projeler** panelinde bir çözüme, projeye, klasöre veya dosyaya sağ tıklayın. Bu komutlar menünün sonundadır:

| Yapılacak iş | Komut | Açılan |
|---|---|---|
| Değişikliklerinizi commit etme | **Git Commit** | **Git Değişiklikleri** |
| Nelerin değiştiğini görme | **Git Diff** | Bir dosya için [karşılaştırma](#compare-a-file), bir klasör için **Git Değişiklikleri** |
| Geçmişi okuma | **Git Show Log** | **Çıktı** panelinde günlük |
| Deponun grafiğini görme | **Git Workbench'te Göster** | **Git Workbench** |

## Hazırlama ve commit {#stage-and-commit}

**Görünüm > Git Değişiklikleri**'ni açın. Panel sağdadır.

6.0.1'den itibaren, çözüm veya açık klasör bir Git deposunda değilse panelde **Git Deposu Oluştur** seçeneğini belirleyin. Bu, depoyu o klasörde oluşturur, yoksa .NET için bir `.gitignore` ekler ve hiçbir şey işlemez. İlk dal, Git ayarınız `init.defaultBranch` ne diyorsa o adı alır. Çalışma alanı [güvenilir](first-project.md#open-a-project-you-already-have) olmalıdır.

1. **Not staged** içinde bir dosyanın üzerine gelin ve **Hazırla**'yı veya listenin üstünde **Tümünü Hazırla**'yı seçin.
2. Commit iletisini yazın.
3. **Commit**'i seçin veya iletide Ctrl+Enter tuşlarına basın.

Son commit'i düzeltmek için önce **Düzelt**'i seçin. İleti boşsa OpenDevelop son commit'inkini doldurur.

**Değişiklikleri At**, hazırlanmamış olanı atar. OpenDevelop size iki kez sorar. Yeni dosyalar silinir. Bunu geri alamazsınız.

Üstteki düğmeler getirme, çekme, gönderme ve stash işlemlerini yapar. **Çek** veya **Gönder** üzerindeki sayı kaç commit beklediğini söyler.

6.0.1'den itibaren, bir işlemeden sonra panel onun karmasını ve konusunu gösterir. Uzak deposu olmayan bir depoda **Fetch**, **Çek** ve **Gönder** gridir.

Bir dosya, OpenDevelop'ta kaydettiğiniz, oluşturduğunuz, sildiğiniz veya yeniden adlandırdığınız anda listede görünür.

## Dosya karşılaştırma {#compare-a-file}

**Git Değişiklikleri** içinde veya bir commit'in ayrıntılarında bir dosyaya çift tıklayın. Bir sekme bütün dosyayı öncesi ve sonrasıyla yan yana gösterir. Alt+Down ve Alt+Up sonraki ve önceki değişikliğe gider.

![Sağda Git Değişiklikleri ve Program.cs karşılaştırması](../../manual/images/git-changes.png)

Commit edilmemiş değişikliklerde bütün dosyayı almak zorunda değilsiniz:

- **Tek bir değişiklik:** iki taraf arasındaki düğmelerle onu hazırlayın, hazırlıktan çıkarın veya atın.
- **Bazı satırlar:** onları seçin, sağ tıklayın ve **Seçili Satırları Hazırla**, **Seçili Satırları Hazırlıktan Çıkar** veya **Seçili Satırları At**'ı seçin.

UTF-8 metin olmayan bir dosya yalnızca bütün olarak hazırlanabilir.

## Git Workbench {#git-workbench}

**Görünüm > Git Workbench**'i açın. Bir sekme en yeni 300 commit'i dalları, etiketleri ve stash girdileriyle gösterir. **Daha Fazla Yükle** daha eskilerini getirir.

![Git Workbench'te küçük bir deponun grafiği](../../manual/images/git-workbench.png)

| Yapılacak iş | Nasıl |
|---|---|
| Bir commit'i ve dosyalarını görme | Seçin |
| İki commit'i karşılaştırma | İkisini de seçin |
| Commit bulma | **Commit bul** kutusuna ileti, yazar, dal, etiket veya karma yazıp Enter tuşuna basın. Yalnızca yüklenen commit'lere bakar |
| Tek bir dalı gösterme veya uzak dalları gizleme | Araç çubuğundaki dal listesini ve **Uzak dalları göster**'i kullanın |
| Dal veya etiket oluşturma, cherry-pick, revert, checkout veya reset | Bir commit'e sağ tıklayın |
| Dalı checkout etme, birleştirme, rebase, gönderme, yeniden adlandırma veya silme | Grafikte adına sağ tıklayın. Çift tıklama onu checkout eder |
| Stash girdisini uygulama veya bırakma | Sağ tıklayın |

Bir komut çalışma kaybettirmeden, commit'leri yeniden yazmadan veya bir uzak depoyu değiştirmeden önce OpenDevelop size sorar.

Açık bir dosyada kaydetmediğiniz metin varsa checkout ve hard reset önce size sorar. **İptal** metni korur.

Depoda alt modüller varsa depolar listesinden birini seçin.

### Hangi etiketlerin gönderildiğini görme {#see-which-tags-are-pushed}

| Grafiğin gösterdiği | Etiket |
|---|---|
| `v1.0 \| origin` | `origin` uzak deposunda |
| `v1.0 \| ↑` | Hiçbir uzak depoda değil |
| `v1.0 \| origin ≠` | `origin` üzerinde başka bir commit'te |
| `v1.0` | Bilinmiyor. Uzak depoya sormak için **Yenile**'yi seçin |

Bir dalı gönderdiğinizde OpenDevelop uzak depoda olmayan etiketleri sunar ama seçmez: bir etiket bir yayını başlatabilir. Tek bir etiketi göndermek veya silmek için ona sağ tıklayın.

## Çakışmaları çözme {#resolve-conflicts}

Bir birleştirme, rebase, cherry-pick veya revert bir çakışmada durduğunda **Git Değişiklikleri** açılır ve **Devam** ile **Durdur**'u gösterir.

1. Çakışmalı bir dosyaya çift tıklayın. İki taraf üstte, sonuç alttadır.
2. Her çakışma için sonucun solunda **Sol**, **Sağ** veya **Her İkisi**'ni seçin ya da sonucu düzenleyin. Alt+Down sonraki çakışmaya, Alt+Up öncekine gider.
3. **Conflicts left** 0 olduğunda **Çözüldü Olarak İşaretle**'yi seçin. Bu, dosyayı kaydeder, hazırlar ve sekmeyi kapatır.
4. Bütün dosyalar çözüldüğünde **Git Değişiklikleri** içinde **Devam**'ı seçin. Bir birleştirmeden sonra bu, birleştirme commit'ini yapar.

![Plant.cs içinde her birinin yanında Sol, Sağ ve Her İkisi olan üç çakışma](../../manual/images/git-merge.png)

Bütün bir dosyanın bir tarafını almak için **Git Değişiklikleri** içinde sağ tıklayın ve **Tek Tarafı Kullan**'ı seçin. Bu, resimler ve bir tarafın sildiği dosya için de yoldur.

**Durdur** önceki duruma döner. Çözdüğünüz çakışmalar kaybolur.

## Seçenekler {#options}

**Araçlar > Seçenekler > Git AddIn** altında:

| Seçenek | Varsayılan |
|---|---|
| **Yeni dosyaları Git'e otomatik olarak ekle** | Açık |
| **Silinen dosyaları Git'ten otomatik olarak kaldır** | Açık |
| **git yolu (boş: bul)** | Boş |
| **Git Workbench: bir kerede yüklenecek commit sayısı** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Açık |

## Sınırlar {#limits}

- [Güvenmediğiniz](workspace-trust.md) bir klasörde depoya bakabilir, ancak değiştiremezsiniz: `git`, deponun adlandırdığı programları başlatabilir.
- Etkileşimli rebase yoktur ve uzak depo ekleyemez veya düzenleyemezsiniz.
- [Web sürümünde](web.md) de GitHub depoları için bu görünümler vardır. [Kancası, SSH'si ve Git LFS'si yoktur](web.md#git).

Geliştiriciler bu görünümleri Windows ve macOS'ta, [çakışmaları çözen](#resolve-conflicts) sekmeyi yalnızca Windows'ta denedi. Ben denemedim.

## Diğer Git işleri {#other-git-work}

Diğer her şey için **Terminal** panelini açın ve orada `git` kullanın. **Git Workbench** sonucu kendiliğinden gösterir. Terminal, **Terminalde Aç** ile sağ tıkladığınız projenin klasöründe başlar.

Bir GitHub deposunu klonlamak için [GitHub](github.md) sayfasına bakın.
