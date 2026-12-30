<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Git ile sürümleri saklayın

Neyi değiştirdiğinizi görün, commit edin ve geçmişte yeniden bulun.

Bu, IDE’deki **Git ile sürümleri saklayın** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir depo açın {#open}

Klasörü bir Git deposu olan bir çözüm açın. Yeni bir çözüm için önce "Terminal" panelinde bu komutları çalıştırın:

```bash
git init
dotnet new gitignore
```

## 2. Bir dosyayı değiştirin {#change}

Düzenleyicide birkaç satırı değiştirin ve dosyayı kaydedin. Kenar boşluğu hangi satırların yeni veya değişmiş olduğunu gösterir.

## 3. Değişikliklerinize bakın {#changes}

"Git Değişiklikleri" paneli değiştirdiğiniz dosyaları listeler. Son commit ile karşılaştırmak için birine çift tıklayın.

IDE’deki düğme: **Git değişikliklerini göster**

## 4. Commit edin {#commit}

"Git Değişiklikleri" panelinde birbirine ait dosyaları artı düğmesiyle hazırlayın. Ne yaptığınızı birkaç sözcükle yazın ve "Commit" düğmesini seçin. Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Geçmişi görün {#history}

Git Workbench tüm commit'leri ve dalları gösterir. Neyi değiştirdiğini görmek için bir commit seçin.

IDE’deki düğme: **Git Workbench'i aç**

## 6. Bir dalda çalışın {#branch}

Bir dalda, ana sürüme dokunmadan bir şey deneyebilirsiniz. Git Workbench'te en yeni commit'e sağ tıklayın ve bir dal oluşturun. Başka bir dala dönmek için adına çift tıklayın. Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [Git](../../../manual/git.md)
