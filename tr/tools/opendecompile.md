# OpenDecompile {#opendecompile}

OpenDecompile .NET bütünleştirilmiş kodlarını açar ve C# olarak gösterir. IDE olmadan tek başına OpenDevelop'un kaynak koda dönüştürücü eklentisidir. Ne durumda olduğunu görmek için önce [Bağımsız araçlar](README.md) sayfasını okuyun: yalnızca Apple silicon işlemcili macOS'ta derlenip denendi ve henüz indirilebilecek bir şey yok. Simgesi MIT lisanslı [Project Roma](https://github.com/lextudio/project-roma) projesinden gelir.

## Neler yapabilirsiniz {#what-you-can-do}

- Bir bütünleştirilmiş kodu açın ve **Bütünleştirilmiş Kodlar** panelinde içinde gezinin.
- **Ara** panelinde arayın ve **Çözümle** panelinde bir şeyin nerede kullanıldığını bulun.
- Kaynak koda dönüştürülmüş kodu düzenleyicide okuyun.
- Kaynak koda dönüştürücünün **Dosya**, **Görünüm** ve **Pencere** menülerini kullanın.
- Arabirim dilini seçin. IDE'de olduğu gibi sistemi izler ve aynı dillere sahiptir.

ILSpy gibi çalışır: bütünleştirilmiş kodlar kendine ait bir panelde ağaç olarak durur. IDE'de ise bunlar projedir, ama işlevler aynıdır. [OpenDevelop'u ILSpy yerine kullanma](../manual/ilspy.md) onları anlatır.

## Neleri yoktur {#what-it-does-not-have}

Projeler, derlemeler ve hata ayıklayıcı yoktur. Metin düzenleyicisi yalnızca kodu göstermek içindir.

## Denenmeyenler {#not-tried}

- Windows ve Linux.
- [O sayfanın](../manual/ilspy.md#not-tried) denenmedi diye listelediği her şey.
