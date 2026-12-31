# Android SDK ve öykünücüler

OpenDevelop'un iki penceresi Android araçlarıyla ilgilenir: **Android SDK Yöneticisi** Android SDK'nın bölümlerini yükleyip kaldırır, **Cihaz Yöneticisi** ise Android öykünücüleri dahil tasarımcıların hedefleyebileceği cihazları listeler. İkisi de Android SDK'nın komut satırı araçlarını (`sdkmanager`, `avdmanager`) başlatır ve bildirdiklerini gösterir.

Bu pencereler, `~/Library/Android/sdk` içinde zaten yüklü bir Android SDK ile macOS'ta (Apple silicon) ve aşağıda belirtildiği gibi OpenDevelop 5.9.8 ve 6.0.0'ın bir test sürümüyle denendi. Windows ve Linux denenmedi.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk mobil uygulamanız](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Pencereleri açma {#open-the-windows}

İki giriş de **Araçlar** menüsündedir: **Android SDK Yöneticisi...** ve **Cihaz Yöneticisi...**.

## Hangi Android SDK kullanılır {#which-android-sdk-is-used}

IDE'deki derlemeler ve hata ayıklama aynı SDK'yı kullanır. IDE şunlardan ilkini alır:

1. Projeniz ayarladıysa `AndroidSdkDirectory`.
2. IDE'nin başlatıldığı `AndroidSdkDirectory` ortam değişkeni.
3. Android SDK Yöneticisi'nde seçtiğiniz klasör.
4. `ANDROID_HOME`.
5. `ANDROID_SDK_ROOT`.
6. Sisteminizin olağan klasörü, örneğin macOS'ta `~/Library/Android/sdk`.

3'ten 6'ya kadarki maddelerdeki klasörlerde `platform-tools/adb` veya `platforms` bulunmayan bir klasör atlanır ve bunu hiçbir ileti söylemez. Komut satırındaki bir derleme, SDK Yöneticisi'ndeki seçimi okumaz.

Apple silicon işlemcili macOS'ta, SDK ayarı olmayan yeni bir Android uygulaması IDE'de derlenirken aynı makinede komut satırındaki `dotnet build` XA5207 ile başarısız oldu. Yukarıdaki sırayı veya hata ayıklamayı denemedim.

## Android SDK Yöneticisi {#android-sdk-manager}

![Android SDK Yöneticisi penceresi](../../manual/images/android-sdk-manager.png)

Pencerenin başlığı **Android SDK'ları ve Araçları**'dır. Yukarıdan aşağıya:

- **Android SDK Location**, açılır listesi ve klasöre göz atmak için **...** düğmesi olan bir kutudur. `~/Library/Android/sdk` içindeki test SDK'sı hiçbir ayar olmadan bulundu.
- **Platforms** ve **Tools** sekmeleri. Her biri Name, Version, Size ve Status sütunları olan bir ağaçtır. Ağacın üstündeki ipucu "Check or uncheck items to install or remove." der.
- Sol altta, örneğin "2 Updates Available" yazan bir düğme, "Install: 0" sayacı ve **Değişiklikleri Uygula** düğmesi. Hiçbir şeyin işaretli olmadığı ekran görüntüsünde **Değişiklikleri Uygula** soluktur.

**Platforms** sekmesinde her API düzeyi için bir düğüm vardır, örneğin "API Level 36" ve "Android 15.0 (API 35)", ayrıca her önizleme için bir düğüm. Onay kutusundaki dolu bir kare, düğümün altındaki paketlerin hepsinin değil bazılarının yüklü olduğu anlamına gelir.

Test makinesinde araç 613 paket listeledi; bunların 13'ü yüklüydü: üç platform, dört Build-Tools sürümü, Platform-Tools, iki Command-line Tools sürümü, Emulator, bir sistem görüntüsü ve bir NDK. Listeyi okumak birkaç saniye sürer.

### Paket yükleme ve kaldırma {#install-and-remove-packages}

Paketi işaretleyin veya yüklü bir paketin işaretini kaldırın ve **Değişiklikleri Uygula** düğmesine basın. Status sütunu yükleme sürerken "To be installed", ardından "Installed" gösterdi. Bir kaldırma sırasında metni görmedim.

Bunu küçük `sources;android-30` ("Sources for Android 30") paketiyle denedim. "To be installed", yaklaşık 20 saniye sonra da "Installed" gösterdi ve `~/Library/Android/sdk/sources/android-30` klasörü oluştu. Aynı şekilde yeniden kaldırdım ve klasör gitti. Bu, 6.0.0'ın bir test sürümündeydi. OpenDevelop geliştiricileri 5.9.8'de bir paket yüklemenin "Broken pipe" ile başarısız olabildiğini söylüyor; bunu 5.9.8'de denemedim. Daha büyük paketler ve sistem görüntüleri denenmedi.

Denenmeyenler: **Tools** sekmesi, **...** düğmesi, başka bir SDK konumu seçmek ve "Updates Available" düğmesi.

## Cihaz Yöneticisi {#device-manager}

![Cihaz Yöneticisi penceresi](../../manual/images/android-device-manager.png)

Pencerenin başlığı **Cihazları yönet**'tir. Her tür cihaz için tek bir listesi vardır:

- **Bu bilgisayar**,
- çalışma zamanları ve durumlarıyla **iOS simülatörleri**,
- API düzeyleri ve durumlarıyla **Android öykünücüleri**.

Listenin üstündeki bir satır her kaynağın hazır olup olmadığını söyler, örneğin "iOS simulators: ready   Android emulators: ready". Android öykünücülerinin listesi pencere açıldıktan birkaç saniye sonra görünür. Pencere onu `avdmanager list avd` çalıştırarak okur. Test makinesinde var olan tek sanal cihazı, `maui_preview_35`, "Android API 35" çalışma zamanı ve Shutdown durumuyla gösterdi. `avdmanager`'ın aynı cihazı listelediğini denetledim.

Sağdaki düğmeler **Start**, **Stop**, **Edit...**, **Delete...** ve **Seçicilerde gizle**, ardından **New iOS simulators...** ve **New Android emulator...** ile **Yenile**'dir. İlk beşi seçili satıra etki eder ve hiçbir şey seçili değilken soluktur. **Yenile** bütün kaynakları yeniden okur; denendi ve liste aynı kaldı.

Testte bir satırı fareyle seçemedim; bu yüzden **Start**, **Stop**, **Edit...**, **Delete...** ve **Seçicilerde gizle** denenmedi.

### Yeni Android öykünücüsü {#new-android-emulator}

![Create Android Virtual Device penceresi](../../manual/images/android-new-emulator.png)

**New Android emulator...**, **Create Android Virtual Device** penceresini açar:

- Solda: **Name**, **Base Device**, **Processor**, **OS** ve **Google API'leri** ile **Google Play Store** onay kutuları.
- Ortada: her biri için bir değer bulunan özellikler tablosu (Battery, kameralar, CPU çekirdekleri, GPS, GPU öykünme kipi, LCD yoğunluğu, Memory (RAM), SD kart boyutu ve daha fazlası), her satırın sonunda onu kaldıran bir düğme ve daha fazlası için **Add** düğmeli **Add Property**.
- Sağda: **Ayrıntılar**.
- Altta **İptal** ve **Kaydet**.

Testte pencere açıldığında **Base Device** ve **OS** kutuları boştu ve Mac'in arm64 işlemcisi olmasına ve yüklü sistem görüntüsü arm64 için olmasına rağmen **Processor** `x86_64` gösteriyordu. Yüklü tek görüntü `arm64-v8a` idi; pencerenin onu sunup sunmadığını denetlemedim. Formu doldurmadım, **Kaydet** düğmesine basmadım ve öykünücü başlatmadım.

## Neler denenmedi {#what-was-not-tried}

- Sanal cihaz oluşturma, düzenleme, başlatma, durdurma ve silme.
- Windows ve Linux'ta Cihaz Yöneticisi ile macOS dışındaki herhangi bir sistemde Android SDK Yöneticisi.
- Bir öykünücüde veya telefonda program çalıştırma.
