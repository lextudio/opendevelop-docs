<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Git'te dalları birleştirin

İki dalda çalışın, dalları birleştirin ve bir çakışmayı çözün.

Bu, IDE’deki **Git'te dalları birleştirin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Alıştırma için bir depo açın {#open}

Bir şeyler deneyebileceğiniz ve her şeyin commit edilmiş olduğu bir Git deposundaki bir çözümü açın. "Git ile sürümleri saklayın" kılavuzu böyle bir deponun nasıl oluşturulacağını gösterir.

## 2. Bir dal oluşturun {#branch}

En yeni commit'e sağ tıklayın, "Dal Oluştur" seçeneğini belirleyin ve dala idea adını verin. OpenDevelop, üzerinde bulunduğunuz dalı grafikte gösterir.

IDE’deki düğme: **Git Workbench'i aç**

## 3. Dalda commit edin {#first}

idea dalında olduğunuzdan emin olun: değilseniz grafikte dalın adına çift tıklayın. Bir dosyanın tek satırını değiştirin, dosyayı kaydedin ve "Git Değişiklikleri" panelinde commit edin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Aynı satırı ana dalda değiştirin {#second}

Grafikte ana dalın adına çift tıklayın. Dosyada yeniden eski metin vardır. Aynı satırı başka bir biçimde değiştirin, kaydedin ve commit edin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Birleştirin {#merge}

Grafikte idea dalına sağ tıklayın ve "Geçerli Dalla Birleştir" seçeneğini belirleyin. İki dal da aynı satırı değiştirdiği için Git karar veremez ve "Git Değişiklikleri" paneli bir çakışma gösterir. "Durdur" sizi önceki duruma geri götürür.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. Çakışmayı çözün {#resolve}

"Git Değişiklikleri" panelinde dosyaya çift tıklayın. İki sürüm üstte, sonuç ise alttadır. "Sol", "Sağ" veya "Her İkisi" seçeneğini belirleyin ya da satırı kendiniz yazın. Sonra "Çözüldü Olarak İşaretle" seçeneğini, "Git Değişiklikleri" panelinde ise "Devam" düğmesini seçin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 7. Sonuca bakın {#look}

Grafik, iki dalın nasıl birleştiğini gösterir. idea dalına artık ihtiyacınız yoktur: silmek için adına sağ tıklayın. Commit'leriniz kalır.

IDE’deki düğme: **Git Workbench'i aç**

## Daha fazla bilgi {#read-more}

- [Git](../../../manual/git.md)
