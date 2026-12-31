# Android uygulamaları: öykünücüde derleme ve çalıştırma

Bu sayfa küçük bir Android uygulamasını şablondan bir Android öykünücüsüne kadar, önce komut satırıyla, sonra OpenDevelop'ta **Hata Ayıkla** ile adım adım anlatır. Android SDK'yı yüklemek ve öykünücü oluşturmak için [Android SDK ve öykünücüler](android.md) sayfasına bakın.

![Android öykünücüsünde çalışan şablon uygulama](../../manual/images/android-hello.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk mobil uygulamanız](walkthroughs/first-mobile-app.md).
<!-- /walkthroughs -->

## Önce gerekenler {#what-you-need-first}

- .NET **Android iş yükü**: `dotnet workload install android`.
- Şablonun hedeflediği platformu içeren Android SDK ([Android SDK ve öykünücüler](android.md) sayfasına bakın) ve bir öykünücü (AVD).
- Bir **JDK 17**. Derleme araçları bazı başka sürümleri reddeder; burada kullanılan makinede JDK 8, 11, 17 ve 25 yüklüydü ve 17 kullanıldı.

## Uygulamayı oluşturma ve derleme {#create-and-build-the-app}

```
dotnet new android -n AndroidApp
cd AndroidApp
dotnet build -c Debug
```

**Bu ilk denemede** `error XA5207: Could not find android.jar for API level 37.0` hatasıyla başarısız oldu. Şablon en yeni API düzeyini hedefler ve derleme SDK'yı Android Studio ile OpenDevelop'un SDK Yöneticisi'nin koyduğu `~/Library/Android/sdk` yerine `~/Library/Developer/Xamarin/android-sdk-macosx` içinde aradı. IDE'nin kendi derlemeleri o klasörü bulur ([Hangi Android SDK kullanılır](android.md#which-android-sdk-is-used) bölümüne bakın); komut satırında ya iletinin adlandırdığı platformu yükleyin ya da derlemeye SDK'nın nerede olduğunu söyleyin:

```
dotnet build -c Debug -p:AndroidSdkDirectory=$HOME/Library/Android/sdk -p:JavaSdkDirectory=$(/usr/libexec/java_home -v 17) -p:EmbedAssembliesIntoApk=true
```

Bu derleme yaklaşık bir dakika sürdü ve `bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk` dosyasını oluşturdu. `EmbedAssembliesIntoApk`, APK'yı düz `adb install` ile yüklenebilir yapar; o olmadan bir hata ayıklama derlemesi IDE'nin hızlı dağıtımını bekler.

Bir öykünücü başlatın (**Araçlar > Cihaz Yöneticisi...** veya `emulator -avd NAME`; penceresiz olanı için `-no-window` ekleyin), ardından:

```
adb install -r bin/Debug/net*-android/com.companyname.AndroidApp-Signed.apk
adb shell am start -n com.companyname.AndroidApp/crc64e75cd28e16296800.MainActivity
```

Etkinlik adında üretilmiş bir karma vardır; `adb shell cmd package resolve-activity --brief com.companyname.AndroidApp` sizinkini yazdırır. Uygulama "Hello, Android!" gösterdi.

## OpenDevelop'tan çalıştırma {#run-it-from-opendevelop}

1. **Dosya > Aç** komutunu seçin ve `AndroidApp.csproj` dosyasını belirleyin; OpenDevelop yanında bir `AndroidApp.sln` oluşturur.
2. Öykünücüyü başlatın. Projenin cihaz seçimi **Otomatik** seçeneğini ve bağlı her cihaz veya öykünücüyü sunar (burada `emulator-5554`).
3. **Hata Ayıkla > Çalıştır** (F5) komutunu seçin. **Hata Ayıklama** çıktısı, başlangıçtan yaklaşık bir dakika sonra "Connecting to Android debug adapter..." ve ardından "Connected to Android debug adapter" dedi; uygulama öykünücüde çalışıyordu.

## Neler denendi {#what-was-tried}

macOS'ta (Apple silicon), Android iş yükü 37.2, arm64 bir Android 15 öykünücüsü ve OpenDevelop 6.0 ile: komut satırından derleme, yükleme ve başlatma ile hata ayıklama bağdaştırıcısını bağlayıp uygulamayı çalıştıran **Hata Ayıkla > Çalıştır**. IDE çalıştırması yukarıdaki komut satırı derlemesinden sonra yapıldı; bu yüzden **Hata Ayıklama** paneli derleme çıktısı göstermedi; IDE'nin kendiliğinden aynı SDK ayarıyla derleyip derlemediği **denetlenmedi**. **Denenmedi:** bir Android uygulamasında kesme noktaları, Çalışırken Yeniden Yükleme, gerçek cihazlar, yayın derlemeleri ve imzalama, Windows ve Linux, MAUI Android uygulamaları.
