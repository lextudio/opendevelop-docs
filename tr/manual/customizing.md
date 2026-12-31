# Menüler ve araç çubukları

Araç çubuklarını gösterip gizleyebilir, kendinizinkini oluşturabilir ve menülerde, araç çubuklarında ve bağlam menülerinde ne olduğunu değiştirebilirsiniz. Bu, OpenDevelop 6.0.1'de yenidir. Masaüstü sürümü içindir; web, Android ve iPad sürümlerinde yoktur.

## Özelleştir penceresini açma {#open}

Üç yol vardır:

- **Araçlar > Özelleştir...** komutunu seçin.
- Bir araç çubuğuna veya menü satırına sağ tıklayın ve **Özelleştir...** komutunu seçin.
- Ana pencerenin bir araç çubuğunun sonundaki oka tıklayın, **Düğme Ekle veya Kaldır**, ardından **Özelleştir...** komutunu seçin.

Klavyeyle, menü çubuğuna gitmek için Alt tuşuna, ardından Shift+F10 veya bağlam menüsü tuşuna basın. Bu, araç çubuklarının listesini açar.

Değişiklik hemen yapılır; bu yüzden **İptal** yoktur. Pencereyi **Kapat** ile kapatın.

## Araç çubuklarını gösterme, gizleme ve ekleme {#toolbars}

**Araç Çubukları** sekmesi araç çubuklarını listeler. Bir araç çubuğunun onay kutusu onu gösterir veya gizler.

- **Yeni...** kendi araç çubuğunuzu oluşturur.
- **Yeniden Adlandır...** ve **Sil** kendi araç çubuklarınız içindir.
- **Sıfırla**, IDE'nin değiştirdiğiniz bir araç çubuğunu geri getirir. Önce sorar.

Panellerdeki araç çubukları bu listede yoktur ve onları değiştiremezsiniz.

## Menüleri ve araç çubuklarını değiştirme {#commands}

**Komutlar** sekmesinde neyi değiştireceğinizi seçin: menü çubuğu veya alt menülerinden biri için **Menü çubuğu**, bir araç çubuğu için **Araç çubuğu**, bir bağlam menüsü için **Bağlam menüsü**. Liste içindekileri gösterir.

| Düğme | Ne yapar |
|---|---|
| **Komut Ekle...** | Seçili girdinin önüne bir komut koyar. Bir kategoriden seçin veya arayın. |
| **Sil** | Seçili girdiyi çıkarır. |
| **Yukarıya Taşı**, **Aşağıya Taşı** | Seçili girdiyi taşır. |
| **Grup Başlat** | Seçili girdinin önüne bir ayırıcı çizgi koyar veya onu kaldırır. |
| **Seçimi Değiştir** | Seçili girdinin adını veya görünümünü değiştirir. [Aşağıya](#modify) bakın. |
| **Tümünü sıfırla** | Bütün menüleri ve araç çubuklarını geri getirir ve kendi araç çubuklarınızı siler. Önce sorar. |

Delete tuşu da seçili girdiyi çıkarır; Alt ile yukarı veya aşağı ok tuşu onu taşır.

Ana menünün, ana pencerenin araç çubuklarının ve araç pencerelerinin komutlarını ekleyebilirsiniz. Yalnızca bir bağlam menüsünde bulunan bir komut yalnızca o menüye eklenebilir.

Çıkardığınız bir alt menü veya liste yalnızca **Tümünü sıfırla** ile geri gelir.

Bir menüden veya araç çubuğundan çıkardığınız komut klavye kısayolunu korur. Kısayolları değiştirmek için **Araçlar > Seçenekler > Klavye** sayfasını açan **Klavye...** komutunu seçin. [Klavye kısayolları](shortcuts.md) sayfasına bakın.

### Bağlam menüleri {#context-menus}

Bağlam menüleri listesinde metin düzenleyicisinin, belge sekmelerinin, **Projeler** panelindeki girdi türlerinin, **Çıktı** panelinin, **Hata Listesi** panelinin ve diğer panellerin menüleri alt menüleriyle birlikte bulunur. Menü çubuğunda olduğu gibi girdi ekleyebilir, kaldırabilir, taşıyabilir ve gruplandırabilirsiniz. **İş Parçacıkları** panelinin, hata ayıklayıcının araç ipuçlarının ve Windows Forms tasarımcısının bağlam menüleri listede yoktur.

IDE'nin açık olan başka bir penceresi, değişikliği yeniden başlatmadan sonra veya orada bir sonraki değişikliğinizden sonra gösterir.

### Adlar ve görünümler {#modify}

Bir girdi seçin ve **Seçimi Değiştir** düğmesine basın:

- **Ad...** girdiye başka bir ad verir. Addaki `&`, erişim tuşu olan harfi belirtir.
- **Varsayılan Stil**, **Yalnızca Metin (Her Zaman)**, **Yalnızca Metin (Menülerde)** ve **Resim ve Metin** neyin gösterileceğini belirler. Bir menünün yalnızca adı vardır.
- **Sıfırla** adı ve görünümü geri getirir.

Bir girdinin resmini değiştiremezsiniz.

## Tek bir araç çubuğunun düğmeleri {#add-or-remove-buttons}

Bir araç çubuğunu hızlıca değiştirmek için sonundaki oka tıklayın ve **Düğme Ekle veya Kaldır** komutunu seçin. Onay işareti araç çubuğunda ne olduğunu gösterir. Liste açık kalır; böylece birkaç düğmeyi değiştirebilirsiniz.

## Araç çubuğunu taşıma {#move}

Bir araç çubuğunu sol ucundaki tutamacından sürükleyin. Onu bir satırda herhangi bir yere, en başa da veya kendine ait bir satıra koyabilirsiniz.

## Her şey gizliyse {#get-back}

Menü çubuğunun satırına sağ tıklayın ve **Özelleştir...** komutunu seçin. Bu, bütün araç çubukları gizli ve bütün menüler boş olduğunda da çalışır.

## Değişiklikler nerede saklanır {#where}

Değişiklikleriniz [ayarlar klasöründeki](windows.md#where-layouts-are-stored) `CommandBars.xml` dosyasındadır. Yalnızca IDE'nin olduğu halden farklı olanı tutar; bu yüzden sonraki bir sürüm kendi komutlarını ekleyebilir.
