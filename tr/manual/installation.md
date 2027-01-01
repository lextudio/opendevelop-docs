---
description: OpenDevelop'u Windows, macOS veya Ubuntu'da indirip yükleyin; gerektirdiği .NET çalışma zamanını ve SDK'yı seçin.
---

# OpenDevelop'u yükleme

OpenDevelop'u hiçbir şey yüklemeden denemek için [web sürümünü](web.md) Chrome veya Edge'de açın. Bu bir önizlemedir ve yüklediğiniz sürüm kadar kararlı değildir.

## Gerekenler {#what-you-need}

- Windows, macOS veya Ubuntu yüklü bir bilgisayar. [Desteklenen sistemler](#supported-systems) bölümüne bakın. [Android tabletler](../features/mobile-and-web.md#on-an-android-tablet) ve [iPad](../features/mobile-and-web.md#on-the-ipad) için sürümler yakında geliyor.
- OpenDevelop'un kendisini çalıştıran [.NET 11 çalışma zamanı](https://dotnet.microsoft.com/download/dotnet/11.0).
- Projelerinizi derleyen bir .NET SDK. SDK yükleyicisi eşleşen çalışma zamanını da içerir; bu yüzden .NET 11 SDK ikisini de karşılar. Yeni projeler, çalışma zamanı da yüklüyse .NET 10'u, değilse elinizdeki en yeni sürümü hedefler.
- Elinizdeki projeler için: [SDK stilinde](projects.md#sdk-style) olmalıdırlar. Daha eski proje dosyaları desteklenmez.

## Desteklenen sistemler {#supported-systems}

| Sistem | İşlemci | Destek |
|---|---|---|
| Windows | x64, ARM64 | Resmî |
| macOS | Apple silicon | Resmî |
| Ubuntu 26.04 veya daha yeni | x64, ARM64 | Resmî |
| Diğer Linux dağıtımları | x64, ARM64 | Olanaklar ölçüsünde |

**Resmî**, OpenDevelop'u bu sistem için derleyip test ettiğimiz ve orada ortaya çıkan hatalar üzerinde çalıştığımız anlamına gelir.

**Olanaklar ölçüsünde**, OpenDevelop'un orada çalışabileceği, ancak bizim bunu test etmediğimiz anlamına gelir. Dağıtımda glibc 2.43 veya daha yeni bir sürüm bulunmalıdır. Bir hatayı bildirebilirsiniz, ancak düzeltme sözü vermiyoruz. Hata Ubuntu'da da ortaya çıkıyorsa bunu bildiriminizde belirtin.

Bu el kitabında Linux'taki IDE hakkında yazılanlar Ubuntu için geçerlidir.

## İndirme ve başlatma {#download-and-start}

Sisteminize uygun dosyayı [sürümler sayfasından](https://github.com/lextudio/OpenDevelop/releases) indirin ve sürüm notlarındaki bilinen sorunları okuyun.

**Windows.** `OpenDevelop-win.7z` dosyasını ayıklayın. Windows 11 `.7z` dosyalarını kendisi açar; daha eski sürümlerde 7-Zip gerekir. `OpenDevelop.exe` dosyasını, ARM64 makinede ise `OpenDevelopARM64.exe` dosyasını çalıştırın.

Sürümlerde, Windows 11 için `OpenDevelop-setup.exe` de vardır. Bu program OpenDevelop'u indirir, bir klasör sorar ve oraya yükler. En son sürümü alır. Kullanıcı profilinizdeki bir klasör için yönetici hakları gerekmez. Kurulum programı .NET'i yüklemez: çalışma zamanı eksikse uyarır. IDE başlamazsa [Windows'ta OpenDevelop'u başlatma](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) sayfasına bakın.

**macOS.** `OpenDevelop-macos.dmg` dosyasını açın ve OpenDevelop'u Uygulamalar klasörüne kopyalayın. macOS ilk seferde internetten indirilen programın açılıp açılmayacağını sorar: **Aç** seçeneğini seçin. OpenDevelop 6.0.0 sürümünden itibaren imzalıdır ve Apple tarafından denetlenmiştir.

macOS daha eski bir sürümü açmayı reddederse karantina işaretini kaldırın ve yeniden başlatın:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu ve diğer Linux dağıtımları.** `OpenDevelop-linux-x64.tar.xz` veya `OpenDevelop-linux-arm64.tar.xz` dosyasını ayıklayın ve içindeki `OpenDevelop` dosyasını çalıştırın. Başlamazsa gerektirdiği kitaplıklar için [Linux'ta OpenDevelop'u başlatma](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) sayfasına bakın.

6.0.1'den başlayarak `OpenDevelop` başlatma betiği, `PATH` içinde olmayan bir .NET SDK'sını da, örneğin `~/.dotnet` içinde, bulur. Bir .NET 11 çalışma zamanı bulamazsa neyin yükleneceğini söyler.

Dosya ve klasör açan veya kaydeden iletişim kutuları `zenity` veya `kdialog` kullanır. İkisi de yüklü değilse böyle bir iletişim kutusu görünmez. Ubuntu'da `sudo apt install zenity` komutuyla birini yükleyin.

## .NET SDK'yı seçme {#choose-the-net-sdk}

OpenDevelop, projelerinizi **Araçlar > Seçenekler > Genel > .NET SDK** sayfasında seçili SDK ile derler, hatalarını ayıklar ve test eder. Varsayılan, bütün sistem için yüklenmiş olan SDK'dır.

Sayfa, OpenDevelop'un bulduğu SDK'ları .NET SDK 11'e kadar listeler. Daha yeni bir SDK veya bir klasöre ayıkladığınız bir SDK gibi başka bir SDK kullanmak için **Özel Yol Ekle...** seçeneğini belirleyin.

### Windows'ta derleme araçları {#build-tools}

Windows'ta aynı sayfada **Derleme Araçları** grubu bulunur. .NET projelerinizi hangi programın derleyeceğini belirler:

- **.NET projelerini .NET CLI ile derle**, varsayılan seçenektir.
- **.NET projelerini Visual Studio MSBuild'i ile derle**. Geri yükleme, derleme, yeniden derleme, temizleme ve yayımlama bu durumda o programla, yukarıda seçtiğiniz SDK ile çalışır. Yayımlama bu seçenekle denenmedi.

Altında kullanılacak Visual Studio veya Build Tools seçilir: en yenisini alan **Otomatik**, listeden biri veya seçtiğiniz bir klasör. [C++ projeleri](cpp-projects.md) ve bunlara başvuran projeler, yukarıda ne seçerseniz seçin her zaman buna ihtiyaç duyar. Seçtiğiniz artık yoksa bir ileti görürsünüz. OpenDevelop onun yerine başkasını almaz. Değişiklik yeniden başlatmadan hemen uygulanır.

MSBuild ile şunlara dikkat edin:

- F# projeleri, Visual Studio Installer ile eklediğiniz F# derleyicisine ihtiyaç duyar. O yoksa .NET CLI kullanın.
- Visual Studio seçilen SDK için çok eskiyse, OpenDevelop aynı klasörden bu Visual Studio'nun kullanabildiği ve projeleriniz için yeterince yeni olan en yeni eski SDK'yı alır. Böyle bir SDK yoksa veya `global.json` SDK'yı sabitliyorsa bir ileti bunu bildirir. Bu durum denenmedi.
- OpenAvalon kullanan bir proje, OpenDevelop 6.0.1 ile gelen OpenAvalon sürümüne veya daha yenisine ihtiyaç duyar. Daha eski sürümler MSBuild ile derlenmez.
- İkinci bir dilde kaynakları olan proje `MSB3086` ile durabilir. Bkz. [Sorun giderme](troubleshooting.md#al-exe).

## Güncelleştirmeler {#updates}

**Yardım > Güncelleştirmeleri Denetle** daha yeni bir sürüm arar. Güncelleştirmek için yeni sürümü indirin ve eskisinin yerine koyun. Ayarlarınız program klasöründe değil, kullanıcı hesabınızın bir klasöründe tutulur.

::: tip 6.0.0'ın bir sürüm adayını kullanıyorsanız
**Güncelleştirmeleri Denetle**, RC9 ve sonrasında en son sürümü önerir. RC8 ve öncesinde en son sürüme sahip olduğunuzu söyler: en son sürümü [sürümler sayfasından](https://github.com/lextudio/OpenDevelop/releases) kendiniz indirin.
:::

OpenDevelop'u Windows'ta `OpenDevelop-setup.exe` ile yüklediyseniz güncelleştirmek için bu programı yeniden çalıştırın. OpenDevelop'u Windows'un **Ayarlar > Uygulamalar** bölümünde kaldırabilirsiniz.

## IDE'nin dili {#language-of-the-ide}

Menülerin ve pencerelerin dilini **Araçlar > Seçenekler > Genel > Arabirim Dili** sayfasında seçin. İngilizcenin yanında 21 dil daha vardır: Çince (Basitleştirilmiş ve Geleneksel), Çekçe, Felemenkçe, Fince, Fransızca, Almanca, Macarca, İtalyanca, Japonca, Korece, Norveççe, Lehçe, Portekizce (Portekiz ve Brezilya), Rumence, Rusça, İspanyolca (İspanya ve Meksika), İsveççe ve Türkçe.

OpenDevelop 6.0.2'den itibaren menü satırının sağ ucunda, **Oturum aç** seçeneğinin veya GitHub hesabınızın solunda bulunan dil düğmesini de kullanabilirsiniz. Dilleri kendi adlarıyla listeler, geçerli olanın yanında onay işareti bulunur ve seçiminiz hemen uygulanır. Düğme fare içindir. Klavyeyle seçenek sayfasını kullanın.

Birçok metin, henüz anadili konuşurlarının okumadığı yapay zekâ çevirisidir. Yanlış olanları [dilinizle ilgili sorun kaydında](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) bize bildirin.

Sonraki adım: [İlk projeniz](first-project.md).
