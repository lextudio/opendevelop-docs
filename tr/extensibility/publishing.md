# Paketleme ve yayımlama

Eklentiler GitHub Releases üzerinde `.odaddin` dosyaları olarak yayımlanır. Kayıt ve merkezi bir onay yoktur.

Eklentiler OpenDevelop 6.0.0 veya sonrasını gerektirir; bunu README dosyanızda ve sürüm notlarınızda belirtin.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir eklenti yayımlayın](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Paketi oluşturma {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

Sonuç `bin/odaddin/<project name>.odaddin` dosyasıdır. Sürüm sizin yerinize bildirime yazılır. `1.2.3` veya `1.2.3-rc.1` gibi bir [Anlamsal Sürüm](https://semver.org/) olmalıdır.

Paketi sınamak için Eklenti Yöneticisi'nde **Arşivden yükle...** komutunu seçin.

## Yayımlama {#publish-it}

**Herkese açık** bir GitHub deposunda bir yayın oluşturun. Etiketi `v` harfi ve ardından paketin sürümüdür:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- Etiket ile paketteki sürüm eşleşmelidir. Aksi halde OpenDevelop onu yüklemez.
- Dosya adını her yayında aynı tutun. OpenDevelop eklentiyi bununla tanır.
- Bir yayın birkaç eklenti içerebilir. Bu durumda hepsi aynı sürümü paylaşır.
- Deneme sürümlerini ön sürüm olarak işaretleyin. OpenDevelop'un son sürümü onları yalnızca Eklenti Yöneticisi'nde **Ön sürümleri göster** işaretliyken gösterir.

## Kullanıcılar nasıl yükler {#how-users-install-it}

Kullanıcılar deponuzu `owner/repo` biçiminde **Araçlar > Seçenekler > Eklentiler > Güvenilen depolar** altına ekler. Bundan sonra Eklenti Yöneticisi eklentilerinizi ve güncelleştirmelerini sunar. Kullanıcılara size neden güvenebileceklerini söyleyin; çünkü bir eklenti, kendi işleminde bile olsa onların bütün haklarıyla çalışır.

## Diğer yayımlama yolları {#other-ways-to-publish}

MIT Lisansı altındaki yararlı eklentiler, varsayılan olarak güvenilen [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposu için önerilebilir. Bir eklentiyi [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose) deposunda "New add-in proposal" sorun kaydıyla önerin. Onay garanti değildir. [OpenDevelop'un katkı kılavuzu](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) seçenekleri karşılaştırır.
