# OpenProbe {#openprobe}

OpenProbe, .NET programlarının profilini çıkarır. IDE olmadan tek başına OpenDevelop'un Profiler eklentisidir. Ne durumda olduğunu görmek için önce [Bağımsız araçlar](README.md) sayfasını okuyun: yalnızca Apple silicon işlemcili macOS'ta derlenip denendi ve henüz indirilebilecek bir şey yok.

## Neler yapabilirsiniz {#what-you-can-do}

- **Programın Profilini Çıkar:** bir programı bağımsız değişkenleri ve çalışma diziniyle başlatın ve ilk talimatından itibaren kaydedin. Program bir yürütülebilir dosya, bir uygulama ana bilgisayarı veya bir .NET `.dll` dosyasıdır. **CPU** veya **ayırma** profili oluşturmayı seçin. IDE'de de artık bu komut **Analiz > Profil Oluşturucu** altında vardır.
- CPU veya ayırma profili için **çalışan bir işleme ekleyin**.
- Kendiniz başlattığınız bir programı beklemek için bir **tanılama bağlantı noktası** kullanın.
- Bir işlemin **yığın anlık görüntüsünü** veya **bellek dökümünü** alın.
- `.nettrace`, `.gcdump` ve döküm dosyalarını açın ve Insights ile okuyun.

## Neleri yoktur {#what-it-does-not-have}

Proje veya hata ayıklayıcı gerektiren komutlar OpenProbe'da gizlidir. IDE'deki **Seçili Testlerin Profilini Çıkar** bunun bir örneğidir.

## Denenmeyenler {#not-tried}

- Windows ve Linux.
- Bu sayfa hangi programların ve çalışma zamanlarının profilini çıkarabildiğini söylemez. Bunu bu sayfa için sınamadım.

## Ayrıca bakın {#see-also}

- [Ek eklentiler](../manual/extra-addins.md): IDE'deki Profil Oluşturucu ve orada nelerin çalıştığı.
