---
title: 'Tarayıcıda, Android tabletlerde ve iPad''de OpenDevelop'
description: Ücretsiz OpenDevelop IDE'sini Chrome veya Edge'de hiçbir şey yüklemeden deneyin. Android tablet ve iPad sürümleri yakında geliyor. Her birinin neler yapabildiği ve neleri içermediği.
---

# Tarayıcıda, Android tabletlerde ve iPad'de {#on-android-tablets-and-in-the-browser}

<a id="android-平板版和网页版"></a><a id="android-平板版與網頁版"></a>

OpenDevelop **bir web sayfasında** da çalışır: [ide.opendevelop.net](https://ide.opendevelop.net/) adresinde sonraki sürümün önizlemesi vardır. **Android tabletler** ve **iPad** için sürümler yakında geliyor. Bunların hepsi gerçek IDE'dir, küçültülmüş bir kopya değildir: çalışma alanı, düzenleyici ve C# hizmeti masaüstündekiyle aynıdır; hepsini [OpenAvalon](/openavalon/) çizer.

::: info Android ve iPad sürümleri henüz kullanıma sunulmadı
Bu sürümler bugün indirilemez ve henüz belirlenmiş bir tarih yoktur. Bu sayfa, geliştirme derlemelerinin neler yaptığını anlatır. İlk sürümden önce değişebilir.
:::

## Bir bakışta {#at-a-glance}

| | Masaüstü | Tarayıcı | Android tablet | iPad |
|---|---|---|---|---|
| Durum | Yayımlandı: [yükleyin](../manual/installation.md) | Önizleme: [açın](https://ide.opendevelop.net/) | Yakında | Yakında |
| Gereksinimler | Windows, Apple silicon üzerinde macOS veya Ubuntu; .NET 11 ile | Bilgisayarda Chrome veya Edge | Android 11 veya daha yeni bir sürüme sahip ARM64 tablet | iPadOS 17 veya daha yeni bir sürüm |
| Kod tamamlama ve hata işaretleriyle C# düzenleme | Evet, Visual Basic de | Evet, Visual Basic de | Evet | Evet |
| Derleme ve NuGet paketlerini geri yükleme | Evet | Evet | Evet | Evet |
| WPF tasarımcısı | Evet | Evet | Evet | Hayır |
| Windows Forms tasarımcısı | Evet | Evet | Hayır | Hayır |
| Konsol, WPF ve Windows Forms programlarını çalıştırma ve hatalarını ayıklama | Evet | Evet | Evet | Evet |
| ASP.NET Core programlarını çalıştırma ve hatalarını ayıklama | [Evet](../../manual/web-projects.md) | Hayır | Evet | Evet |
| Hot Reload | [Evet](../manual/debugging.md#change-code-while-it-runs) | Hayır | Hayır | Hayır |
| Birim testleri | [Evet](../../manual/unit-testing.md) | Hayır | xUnit.net v3 ve MSTest | Hayır |
| Program yayımlama | [Evet](../../manual/publishing.md) | Hayır | Denenmedi | Denenmedi |
| Git | Evet, bilgisayarınızdaki Git ile ve her sunucuyla | Evet, Git'in kendisi, GitHub depolarıyla | Evet, Git'in kendisi | Evet, uygulamanın parçası olan bir Git |
| Kodlama ajanlarıyla sohbet | [Evet](../../manual/chat.md) | Hayır | Hayır | Hayır |
| Terminal | Evet, sisteminizin kabuğuyla | Evet, küçük bir komut kümesiyle | Evet, Android'in kabuğuyla | Evet, küçük bir komut kümesiyle |

## Tarayıcıda {#in-the-browser}

[ide.opendevelop.net](https://ide.opendevelop.net/) adresini açtığınızda IDE karşınızdadır. .NET dahil hiçbir şey yüklemeniz gerekmez: sayfayla birlikte bir .NET SDK gelir.

- **Bir fikri istediğiniz zaman deneyin.** Yeni bir proje yeterlidir: C#, Visual Basic veya F# ile bir konsol programı, WPF penceresi, Windows Forms formu veya kitaplık. Bunun için [oturum açmanız veya hazırlık yapmanız gerekmez](../../manual/web.md#make-a-project).
- **Bilgisayar kurulumu yapmadan C# öğrenin.** Yeni başlayanlar Visual Studio, Visual Studio Code ve .NET SDK olmadan [ilk programlarını yazıp çalıştırabilir ve hatalarını ayıklayabilir](../../manual/web.md#learn-csharp).
- **Açık kaynaktır.** OpenDevelop'un tamamı gibi MIT Lisansı altındadır. Herkes [kodu](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Launchers/Browser) alabilir, değiştirebilir ve kendi kopyasını çalıştırabilir.
- **Sunucuda değil, sayfada çalışır.** IDE, derleyiciler ve programınız, Chrome veya Edge'in korumalı alanında çalışan WebAssembly'dir. Sunucu dosyaları gönderir ve Git kullandığınızda Git'in isteklerini GitHub'a iletir. [Hiçbir şey saklamaz](../../manual/web.md#open-source). NuGet paketleri doğrudan nuget.org'dan gelir.
- **Bir program üzerindeki bütün çalışma için yapılmıştır:** oluşturma, düzenleme, tasarlama, derleme, çalıştırma ve hata ayıklama.
- **Bir GitHub deposunu adresiyle açın:** `https://ide.opendevelop.net/open/<owner>/<repository>` depoyu klonlar ve çözümünü açar. Değişikliklerinizi Git ile commit edip gönderin. Git için [GitHub'da oturum açmanız](../../manual/web.md#github-sign-in) gerekir; diğer her şey oturum açmadan çalışır.
- **Konsol programlarını derleyin, çalıştırın ve hatalarını ayıklayın:** C#, Visual Basic ve F# ile. Koşullu kesme noktaları, adımlama, çağrı yığını, değişkenler ve istisnalar çalışır.
- **Bilgisayarınızdaki bir klasörü açın.** Değişiklikler iki yönde de aktarılır. Böyle bir klasörde tutmadığınız dosyalar, siz sitenin verilerini temizleyene kadar tarayıcıda kalır; sayfayı kapattıktan sonra da silinmez.
- **WPF pencereleri ve Windows Forms formları tasarlayın:** Bu, [OpenAvalon](/openavalon/) kullanan projelerde çalışır. Programı kendi sekmesinde veya penceresinde çalıştırabilir ve hatalarını ayıklayabilirsiniz.

İçermedikleri: Sohbet, Hot Reload, `dotnet publish` ve ASP.NET Core programlarını çalıştırma. F# dosyalarında renklendirme vardır, ancak kod tamamlama yoktur. Firefox ve Safari desteklenmez. İlk ziyarette büyük bir indirme yapılır, bir proje açtığınızda da SDK indirilir; tarayıcı ikisini de sonraki ziyaret için saklar.

El kitabındaki [Tarayıcıda OpenDevelop](../../manual/web.md) sayfası nasıl başlayacağınızı, hangi projeleri çalıştırabileceğini ve dosyalarınızın nerede olduğunu anlatır. Ne zaman değişeceğine kendiniz karar vermek için [web sürümünü kendi sunucunuza koyun](../../manual/web-server.md).

## Android tablette {#on-an-android-tablet}

- C# projelerini NuGet paketleriyle birlikte tabletin kendisinde **düzenleyin ve derleyin**. Derleme için bilgisayar veya sunucu gerekmez.
- **WPF pencerelerini dokunarak tasarlayın:** araç kutusundan bir denetim sürükleyin, taşıyın ve özelliklerini değiştirin.
- Konsol, WPF, Windows Forms ve ASP.NET Core programlarını, ayrıca xUnit.net v3 ve MSTest birim testlerini **çalıştırın ve hatalarını ayıklayın**. Penceresi olan bir program, çalışırken IDE'yi kaplar.
- IDE'de ve terminalde **Git'in kendisini kullanın**.
- **Terminali kullanın.** Ekran klavyesinde bulunmayan Esc, Tab ve Ctrl gibi tuşlar bir sırada gösterilir.

Windows Forms tasarımcısını, F# projelerini, Hot Reload'u, Sohbet'i ve C# ile F# Interactive'i içermez.

Burada anlatılan, tablet üzerindeki IDE'dir. Masaüstü IDE ile Android **için** uygulama yapmak istiyorsanız [Android ve iOS uygulamaları](../../features/mobile.md) sayfasına bakın.

## iPad'de {#on-the-ipad}

- Konsol, WPF, Windows Forms ve ASP.NET Core programlarını iPad'in kendisinde **düzenleyin, derleyin ve çalıştırın**. NuGet paketleri çalışır; derleme için bilgisayar veya sunucu gerekmez.
- Kesme noktaları, adımlama, çağrı yığını ve değişkenlerle **hatalarını ayıklayın**. Penceresi olan bir program, IDE'nin yanında kendi penceresinde açılır.
- IDE'de ve terminalde **Git kullanın**. Git, uygulamanın bir parçasıdır.
- **Dosyalar uygulamasındaki klasörleri açın** ve oradaki dosyaları değiştirin.
- Kod tamamlamayla **XAML düzenleyin**.

iPad'de her şey tek bir uygulamada çalışmak zorundadır. Bu yüzden tasarımcılar, F# projeleri, birim testleri, Hot Reload ve Sohbet yoktur; eklenti de yükleyemezsiniz.

## Neler denendi {#what-was-tried}

Android geliştirme derlemeleri bir öykünücüde çalıştırıldı, henüz gerçek bir tablette çalıştırılmadı; iPad derlemeleri ise iPadOS 17 yüklü bir iPad'de çalıştırıldı. Bunlar geliştiricilerin sonuçlarıdır; bu sayfa için iki sürümü kendim kullanmadım. Web sürümünün herkese açık sitesini Apple silicon işlemcili bir Mac'te, Chromium tabanlı bir tarayıcıda denedim: C# ile konsol ve WPF programları derledim, çalıştırdım ve hatalarını ayıkladım; C# ile bir form, Visual Basic ile de bir form tasarladım.
