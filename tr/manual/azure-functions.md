# Azure Functions

Azure Functions eklentisi, Azure Functions Core Tools (`func`) ile Azure Functions projeleri oluşturur, işlev ekler, onları bilgisayarınızda çalıştırır ve Azurite depolama öykünücüsünü başlatır. Her şey yerel olarak çalışır: Azure hesabı gerekmez ve Azure'a hiçbir şey dağıtılmaz.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Önce gerekenler {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), sürüm 4. Eklenti .NET 8, .NET 9 veya .NET 10 ile yalıtılmış çalışan modeli için projeler oluşturur.
- Seçtiğiniz çerçeve için bir [.NET SDK](dotnet-sdks.md).
- Depolama bağlantısı gerektiren zamanlayıcı, kuyruk ve blob işlevlerini çalıştırmak için [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), örneğin `npm install -g azurite` ile. HTTP işlevleri gerektirmez.

## OpenDevelop'a araçların yerini bildirin {#tell-opendevelop-where-the-tools-are}

`func` veya Azurite eklentinin bakmadığı bir yerde yüklüyse **Araçlar > Seçenekler > Araçlar > Azure Functions** altında seçin. Her kutu otomatik aramanın ne bulduğunu gösterir; onu kullanmak için boş bırakın. Seçtiğiniz dosya tek başına kullanılır: yoksa Azure Functions penceresi bunu söyler.

## Proje oluşturma {#create-a-project}

1. **Araçlar > Azure Functions...** komutunu seçin. Durum satırı `func`, .NET SDK ve Azurite'ten hangilerinin bulunduğunu gösterir.
2. **New Project...** komutunu seçin ve formu doldurun: projenin oluşturulacağı klasör (**Gözat...** ile seçilir), proje adı, hedef çerçeve (`net8.0`, `net9.0` veya `net10.0`) ve ilk işlevin tetikleyici şablonu. **Tamam** seçeneğini seçin.
3. Bekleyin. Apple silicon işlemcili bir Mac'te gerçek bir `func init` ve `func new` yaklaşık 30'ar saniye sürdü. Bittiğinde pencerenin altındaki satır, proje klasörüyle birlikte "Created" der.
4. Yeni `.csproj` dosyasını **Dosya > Aç > Çözüm** ile açın.

**New Function...**, açık çözümün `host.json` dosyası bulunan projesine bir işlev ekler.

## Çalıştırma {#run-it}

**Run (func start)** komutunu seçin. Projenin klasöründe, **Terminal** panelinde `func start` başlatır ve güvenilen bir klasör gerektirir. Terminal işlevleri ve adreslerini listeler; bir HTTP işlevi `http://localhost:7071/api/<name>` adresinde yanıt verir.

**Start Azurite**, verileri OpenDevelop'un yerel uygulama verileri klasöründe olacak şekilde Azurite'i terminalde çalıştırır. **Use Azurite Storage**, projenin `local.settings.json` dosyasında `AzureWebJobsStorage` değerini `UseDevelopmentStorage=true` olarak ayarlar. `func init` ile yapılan bir projede bu değer zaten vardır; bu yüzden bu, başka bir yeri gösteren projeler içindir.

## Neler denendi {#what-was-tried}

Yolun tamamı, Core Tools 4.17.0 ve .NET 11 SDK ile macOS'ta OpenDevelop 6.0'da, IDE'yi yöneten bir testle izlendi: **New Project...** bir HTTP işlevli .NET 10 projesi oluşturdu, proje açıldı, **New Function...** bir zamanlayıcı işlevi ekledi, **Use Azurite Storage** ayarı korudu ve **Run (func start)** projeyi terminalde başlattı; orada `http://localhost:7071/api/Function1` adresine "Welcome to Azure Functions!" ile yanıt verdi. Yaklaşık üç buçuk dakika sürdü. Azurite ile ikinci bir çalıştırma, zamanlayıcı işlevli bir proje oluşturdu, **Start Azurite** ile Azurite'i başlattı ve projeyi çalıştırdı; ana bilgisayar çalıştığını bildirdi. Üçüncü bir çalıştırma, kuyruk işlevli bir proje oluşturdu, kuyruğuna bir ileti koydu, projeyi çalıştırdı ve işlev iletiyi kuyruktan aldı. Azurite olmadan aynı tür proje başlangıçta 10000 numaralı bağlantı noktasında "Connection refused" ile durur. Diğer şablonlar yalnızca IDE dışında elle denendi; Windows ve Linux denenmedi.
