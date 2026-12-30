<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# İlk mobil uygulamanız

Android veya iOS araçlarını kurun, ardından bir uygulamayı derleyin, çalıştırın ve hatalarını ayıklayın.

Bu, IDE’deki **İlk mobil uygulamanız** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. .NET iş yükünü yükleyin {#workload}

"Terminal" panelini açın ve Android için şu satırı çalıştırın:

```bash
dotnet workload install android
```

iOS için bir Mac ve şu satır gerekir:

```bash
dotnet workload install ios
```

Komut yönetici hakları isterse macOS ve Linux'ta başına sudo ekleyin, Windows'ta ise yönetici olarak çalıştırın.

## 2. Platformun araçlarını yükleyin {#tools}

Android: bir JDK 17 yükleyin. Sonra "Araçlar > Android SDK Yöneticisi" komutunu seçin, en yeni platformu ve Tools sekmesinde Platform-Tools, Build-Tools ve Emulator öğelerini işaretleyip "Değişiklikleri Uygula" düğmesine basın.

iOS: Xcode'u App Store'dan yükleyin ve bir kez açın.

## 3. Bir cihaz hazırlayın {#device}

Cihaz Yöneticisi'ni açın, bir Android öykünücüsü veya iOS simülatörü oluşturup başlatın. İlk başlatma birkaç dakika sürer.

IDE’deki düğme: **Cihaz Yöneticisi**

## 4. Uygulamayı oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu, ardından "Android Application" veya "iOS Application" seçeneğini belirleyin. Bir ad girin ve çözümü oluşturun.

## 5. Nerede çalışacağını seçin {#target}

Araç çubuğundaki Çalıştır düğmesinin yanındaki listede cihazlar, öykünücüler ve simülatörler bulunur. "Otomatik" hazır olan birini kullanır.

## 6. Uygulamayı çalıştırın {#run}

F5 tuşuna basın. OpenDevelop uygulamayı derler, cihaza yükler ve başlatır. İlk sefer birkaç dakika sürer; "Çıktı" paneli ne kadar ilerlediğini gösterir.

## 7. Kesme noktasında durun {#breakpoint}

MainActivity.cs dosyasında OnCreate yöntemine, iOS için AppDelegate.cs dosyasında FinishedLaunching yöntemine bir kesme noktası koyun. F5 tuşuna yeniden basın. Hata ayıklayıcı bu bilgisayardaki bir programda olduğu gibi çalışır.

## 8. Uygulamayı değiştirin {#change}

Projede "Hello, Android!" veya "Hello, iOS!" metnini arayın, kendi metninizi yazın ve F5 tuşuna basın.

## 9. Kendi telefonunuzda çalıştırın {#phone}

Android: telefonun geliştirici seçeneklerinde USB hata ayıklamayı açın ve telefonu bağlayın.

iOS: iPhone veya iPad'i Mac ile eşleştirin. Projenin ayrıca bir imzalama kimliğine ve bir sağlama profiline ihtiyacı vardır.

Telefon ardından Çalıştır düğmesinin yanındaki listede görünür.

[iOS cihazları hakkında daha fazlası](../../../manual/ios-apps.md)

## Daha fazla bilgi {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
