<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir eklenti yayımlayın

Eklentinizi paketleyin, paketi test edin ve başkalarının onu GitHub'dan yüklemesini sağlayın.

Bu, IDE’deki **Bir eklenti yayımlayın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Eklentinizi açın {#open}

Çalışan bir eklentinin çözümünü açın. "Basit bir eklenti yazın" kılavuzu nasıl yazılacağını gösterir.

## 2. Paketleyin {#pack}

Projeye sağ tıklayın, "Terminalde Aç" seçeneğini belirleyin ve bu komutu girin:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

bin/odaddin klasöründe artık projenin adını taşıyan ve .odaddin ile biten bir dosya vardır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Paketi test edin {#test}

"Araçlar > Eklenti Yöneticisi" penceresini açın, "Arşivden yükle" düğmesini seçin ve dosyayı belirtin. OpenDevelop'u yeniden başlatın ve eklentinizi kullanıcılarınızın deneyeceği gibi deneyin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. GitHub'da yayımlayın {#release}

Kodu herkese açık bir GitHub deposuna koyun. Orada, web sitesinde veya GitHub CLI ile, v1.0.0 etiketli bir sürüm oluşturun ve dosyayı ekleyin:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Etiket, paketin sürümüyle aynı olmalıdır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Başkalarına nasıl yükleneceğini anlatın {#users}

Kullanıcılar deponuzu "Araçlar > Seçenekler > Eklentiler > Güvenilen depolar" altına owner/name biçiminde girer. Eklenti Yöneticisi o zaman eklentinizi ve güncelleştirmelerini sunar. Bir eklenti, kullanıcısının bütün haklarına sahiptir; bu yüzden kim olduğunuzu belirtin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. Öğrenmeye devam edin {#more}

Kılavuz, sürümlerle ilgili kuralları ve yayımlamanın diğer yollarını listeler.

[Kılavuzu aç](../../../extensibility/publishing.md)

## Daha fazla bilgi {#read-more}

- [AddIns](../../../manual/addins.md)
