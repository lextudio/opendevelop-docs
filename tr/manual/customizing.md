# Menüler ve araç çubukları

Araç çubuklarını gösterip gizleyebilir, kendinizinkini oluşturabilir ve menülerde ve araç çubuklarında ne olduğunu değiştirebilirsiniz. Bu, OpenDevelop 6.0.1'de yenidir. Masaüstü sürümü içindir; web, Android ve iPad sürümlerinde yoktur.

## Özelleştir penceresini açma {#open}

Üç yol vardır:

- **Araçlar > Özelleştir...** komutunu seçin.
- Bir araç çubuğuna veya menü satırına sağ tıklayın ve **Özelleştir...** komutunu seçin.
- Ana pencerenin bir araç çubuğunun sonundaki oka tıklayın, **Düğme Ekle veya Kaldır**, ardından **Özelleştir...** komutunu seçin.

Değişiklik hemen yapılır; bu yüzden **İptal** yoktur. Pencereyi **Kapat** ile kapatın.

## Araç çubuklarını gösterme, gizleme ve ekleme {#toolbars}

**Araç Çubukları** sekmesi araç çubuklarını listeler. Bir araç çubuğunun onay kutusu onu gösterir veya gizler.

- **Yeni...** kendi araç çubuğunuzu oluşturur.
- **Yeniden Adlandır...** ve **Sil** kendi araç çubuklarınız içindir.
- **Sıfırla**, IDE'nin değiştirdiğiniz bir araç çubuğunu geri getirir. Önce sorar.

Panellerdeki araç çubukları bu listede yoktur ve onları değiştiremezsiniz.

## Menüleri ve araç çubuklarını değiştirme {#commands}

**Komutlar** sekmesinde neyi değiştireceğinizi seçin: menü çubuğu veya alt menülerinden biri için **Menü çubuğu**, bir araç çubuğu için **Toolbar**. Liste içindekileri gösterir.

| Düğme | Ne yapar |
|---|---|
| **Komut Ekle...** | Seçili girdinin önüne bir komut koyar. Bir kategoriden seçin veya arayın. |
| **Sil** | Seçili girdiyi çıkarır. |
| **Yukarıya Taşı**, **Aşağıya Taşı** | Seçili girdiyi taşır. |
| **Grup Başlat** | Seçili girdinin önüne bir ayırıcı çizgi koyar veya onu kaldırır. |
| **Tümünü sıfırla** | Bütün menüleri ve araç çubuklarını geri getirir ve kendi araç çubuklarınızı siler. Önce sorar. |

Delete tuşu da seçili girdiyi çıkarır; Alt ile yukarı veya aşağı ok tuşu onu taşır.

Ana menünün, ana pencerenin araç çubuklarının ve araç pencerelerinin komutlarını ekleyebilirsiniz. Bağlam menülerinin komutları sunulmaz.

Bir menüden veya araç çubuğundan çıkardığınız komut klavye kısayolunu korur. Kısayolları değiştirmek için **Araçlar > Seçenekler > Klavye** sayfasını açan **Klavye...** komutunu seçin. [Klavye kısayolları](shortcuts.md) sayfasına bakın.

## Tek bir araç çubuğunun düğmeleri {#add-or-remove-buttons}

Bir araç çubuğunu hızlıca değiştirmek için sonundaki oka tıklayın ve **Düğme Ekle veya Kaldır** komutunu seçin. Onay işareti araç çubuğunda ne olduğunu gösterir. Liste açık kalır; böylece birkaç düğmeyi değiştirebilirsiniz.

## Araç çubuğunu taşıma {#move}

Bir araç çubuğunu sol ucundaki tutamacından sürükleyin. Onu bir satırda herhangi bir yere, en başa da veya kendine ait bir satıra koyabilirsiniz.

## Her şey gizliyse {#get-back}

Menü çubuğunun satırına sağ tıklayın ve **Özelleştir...** komutunu seçin. Bu, bütün araç çubukları gizli ve bütün menüler boş olduğunda da çalışır.

## Değişiklikler nerede saklanır {#where}

Değişiklikleriniz [ayarlar klasöründeki](windows.md#where-layouts-are-stored) `CommandBars.xml` dosyasındadır. Yalnızca IDE'nin olduğu halden farklı olanı tutar; bu yüzden sonraki bir sürüm kendi komutlarını ekleyebilir.
