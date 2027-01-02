# Web projeleri

OpenDevelop, .NET SDK'nın ASP.NET Core proje türlerini oluşturur, derler ve çalıştırır. Bu sayfa her birinin size ne verdiğini ve nasıl çalıştırılacağını gösterir. Adımlar hepsi için aynıdır; bu yüzden önce onlar gelir.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [İlk web sayfanız](walkthroughs/first-web-page.md), [Blazor ile bir web uygulaması yazın](walkthroughs/first-blazor-app.md), [Bir web API'si yazın](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Oluşturma, çalıştırma ve durdurma {#create-run-and-stop}

1. **Dosya > Yeni > Çözüm** komutunu seçin, şablonu arayın ([Proje türleri ve dilleri](templates.md) sayfasına bakın), bir ad girin, konumu denetleyin ve **Oluştur**'u seçin.
2. `Properties/launchSettings.json` içindeki bağlantı noktalarını denetleyin. [Bağlantı noktalarını ayarlama](#set-the-ports) bölümüne bakın.
3. **Derle > Çözümü Derle** komutunu seçin.
4. **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** komutunu seçin. Uygulama `dotnet` ile başlar. Sunucu dinlediği adresi yazdırır, örneğin `Now listening on: http://localhost:5101`. Bu metnin IDE'de nerede göründüğü bu sayfa için denetlenmedi.
5. Bu adresi bir tarayıcıda açın. `launchSettings.json` içindeki başlatma profilinde `"launchBrowser": true` varsa sayfa, sunucu yanıt verir vermez kendiliğinden açılır. **Hata Ayıkla > Çalıştır** da bunu yapar. OpenDevelop geliştiricileri bunu denedi; ben denemedim. Tarayıcı, program başlarken hiçbir şey yazmasa da açılır. Sunucunun önce başlangıç sayfasını çalıştırmasını, böylece oradaki bir kesme noktasının tarayıcı açılmadan durmasını sağlamak için proje seçeneklerinin **ASP.NET Core Launch** sayfasında **Request the start page before the browser opens** seçeneğini işaretleyin. Varsayılan olarak kapalıdır.

Kesme noktasında durmak için bunun yerine **Hata Ayıkla > Çalıştır** ile başlatın. [Web uygulamasında hata ayıklama](#debug-a-web-app) bölümüne bakın.

## Bağlantı noktalarını ayarlama {#set-the-ports}

`Properties/launchSettings.json`, her profil (`http` ve `https`) için bir liste olmak üzere uygulamanın dinlediği adresleri tutar. Bu sayfada kullanılan sürümde OpenDevelop'ta oluşturulan bir proje her adreste `0` bağlantı noktasını alabilir:

```json
"applicationUrl": "http://localhost:0"
```

Uygulama o zaman başlarken "Dynamic port binding is not supported when binding to localhost" iletisiyle durur. Bu, **ASP.NET Core Web API** ile görüldü. Oluşturduğunuz her web projesinde dosyaya bakın ve `0` yerine sabit bir sayı koyun, örneğin:

```json
"applicationUrl": "http://localhost:5100"
```

`https` profilinde değerin iki adresi vardır, örneğin `"https://localhost:7100;http://localhost:5100"`. Projeyi çalıştırmadan önce dosyayı kaydedin. Bu sayfadaki diğer projeler bağlantı noktaları bu şekilde sabit sayılara ayarlanarak çalıştırıldı.

## Proje türleri {#the-project-types}

| Şablon | Ne elde edersiniz | Çalıştırın, ardından |
|---|---|---|
| **ASP.NET Core Empty** | Her isteği bir metinle yanıtlayan `Program.cs` | `GET /` `Hello World!` döndürür |
| **ASP.NET Core Web API** | `/weatherforecast` uç noktası olan `Program.cs`, bir `.http` dosyası, bir OpenAPI belgesi | `GET /weatherforecast` JSON döndürür |
| **ASP.NET Core Web App (Razor Pages)** | `.cshtml` sayfaları ve `.cshtml.cs` sınıflarıyla `Pages/` | `GET /` Ana sayfayı döndürür |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` ve `Views/` | `GET /` Ana sayfayı döndürür |
| **Blazor Web App** | `App.razor`, bir düzen ve `Counter.razor` gibi sayfalarla `Components/` | `GET /` uygulamanın sayfasını döndürür |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; tarayıcıda çalışır | `GET /` uygulamayı yükleyen sayfayı döndürür |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` ve `Services/GreeterService.cs` | gRPC istemcilerini yanıtlar |
| **Worker Service** | `Program.cs` ve `Worker.cs`; web sayfası yok | her saniye bir satır günlüğe yazar |

Her biri OpenDevelop'tan derlenir ve başlar. Her biri için bir bölüm, ardından hepsinin paylaştığı özellikler gelir.

### Web API {#web-api}

`Program.cs`, beş hava tahmininden oluşan bir listeyi JSON olarak döndüren `GET /weatherforecast` yolunu eşler. Geliştirme ortamında şablon ayrıca `/openapi/v1.json` adresinde bir OpenAPI belgesi sunar. Projede örnek bir istek içeren bir `.http` dosyası vardır.

### Razor Pages ve MVC {#razor-pages-and-mvc}

İkisi de sayfaları sunucuda üretir. Razor Pages projesi her sayfayı, yanında `.cshtml.cs` sınıfı olan bir `.cshtml` dosyası olarak ve `Pages/Shared` içinde paylaşılan bir düzenle tutar. MVC projesinde `Controllers/` içinde `HomeController` ve `Views/Home` içinde her eylem için bir görünüm vardır.

### Blazor {#blazor}

**Blazor Web App**, `Counter.razor` gibi bileşenlerini sunucuda işler. **Blazor WebAssembly Standalone App**'in kendine ait sunucu kodu yoktur: tarayıcı .NET çalışma zamanını indirir ve bileşenleri çalıştırır. İkisinde de bileşen, işaretleme ve bir `@code` bloğu olan bir `.razor` dosyasıdır. Düzenleyici `.razor` dosyalarını Razor, `.razor.css` dosyalarını CSS olarak işler.

### gRPC {#grpc}

Hizmet `Protos/greet.proto` içinde tanımlanır ve `Services/GreeterService.cs` onu uygular. Bir tarayıcıdan hizmet adresine gönderilen düz bir istek `400 Bad Request` yanıtı alır, çünkü adres sıradan HTTP değil gRPC konuşur. Onu çağırmak için bir gRPC istemcisi kullanın. Bu sayfa için hiçbir istemci denenmedi.

### Worker Service {#worker-service}

Çalışan hizmeti (worker service) arka planda çalışan ve web sayfası olmayan bir programdır. `Worker.cs` zamanı saniyede bir günlüğe yazan bir döngü içerir ve `Program.cs` onu başlatır. **Hata Ayıkla > Hata Ayıklayıcı Olmadan Çalıştır** ile çalıştırın; günlük satırları programın konsol çıktısında görünür.

Yeni Proje penceresi **Worker Service** adlı iki şablon listeleyebilir. Biri, .NET SDK'nızda yüklüyse Microsoft kimlik şablonu paketinden gelir ve daha eski, farklı bir projedir. Kısa adı `worker` olan girdiyi seçin; pencere kısa adı şablonun açıklamasının altında gösterir.

## Web uygulamasında hata ayıklama {#debug-a-web-app}

İsteği işleyen koda bir kesme noktası koyun, örneğin bir Web API projesinin `/weatherforecast` işleyicisindeki bir satıra, ve **Hata Ayıkla > Çalıştır** komutunu seçin. Uygulama açıldığında bir tarayıcıdan veya `.http` dosyasından istek gönderin. Hata ayıklayıcı o satırda durur ve **Yerel Değişkenler** paneli işleyicinin değişkenlerini gösterir. Denenen bir Web API projesinde panel `index` ve `summaries` değişkenlerini listeledi. [Hata ayıklama](debugging.md) sayfasında anlatılan komutlarla devam edin.

Sayfanın kendi kodunda Chrome, Edge veya Chromium'da hata ayıklanır. Arc desteklenmez. Başka bir Chromium tarayıcısı kullanmak için OpenDevelop'u başlatmadan önce `CHROME_PATH` değişkenini programına ayarlayın. Bunu denemedim.

Tarayıcı yeni, boş bir profille başlar; bu yüzden orada hiçbir sitede oturumunuz açık değildir. Edge konuk olarak açılır, çünkü aksi halde Windows'un iş hesabıyla oturum açar ve verilerinizi eşitler. OpenDevelop, hata ayıklama bitince profili siler. Bunu kodda okudum, denemedim.

## Firefox'ta hata ayıklama {#debug-in-firefox}

[Ek eklentiler](extra-addins.md) arasındaki **Firefox debugger** eklentisi, Firefox'ta ve onun üzerine kurulu tarayıcılarda bir sayfada hata ayıklar. [Node.js](https://nodejs.org/) gerektirir. `.vscode/launch.json` dosyasıyla açtığınız bir klasör içindir. `"type": "firefox"` ve `"request": "launch"` içeren, diskteki bir sayfa için `"file"`, sunucudan gelen bir sayfa için `"url"` ve `"webRoot"` içeren bir yapılandırma ekleyin. Sonra **Hata Ayıklama > Çalıştır**'ı seçin. `attach` yapılandırması desteklenmez. Sayfa yüklenirken çalışan koddaki bir kesme noktası ilk seferde kaçırılabilir. Sayfayı yeniden yükleyin.

Ubuntu'da Firefox bir snap'tir ve geçici profili okuyamaz. Hata ayıklama o zaman "connect ECONNREFUSED" ile sona erer ve Firefox açık kalır. Yapılandırmadaki `"tmpDir"` değerini çalışma alanınızdaki bir klasöre ayarlayın.

Geliştiriciler macOS'ta Zen ile daha eski bir derlemeyle bir sayfada hata ayıkladı. Ben denemedim.

## Web projesinin dosyalarını düzenleme {#editing-the-files-of-a-web-project}

Düzenleyici `.razor` dosyalarını Razor, `.razor.css` dosyalarını CSS ve `.cs` dosyalarını C# olarak renklendirir. `.razor` ve `.cshtml` dosyaları içinde kod tamamlama ve çalışan bir web uygulamasının Çalışırken Yeniden Yüklemesi bu sayfa için denenmedi.

## Yayımlama {#publish}

**Projeler** panelinde web projesine sağ tıklayın ve **Klasöre Yayımla...** komutunu seçin. Komut ASP.NET Core projelerinde vardır. Diğer programlarda bunun yerine [**Yayımla…**](publishing.md) bulunur. Arkasındaki koda göre bir profil, bir yapılandırma ve bir çıktı klasörü (varsayılan `bin/Release/publish`) sorar, `dotnet publish` çalıştırır ve başarılı olursa klasörü açar. `.pubxml` profillerini okuyabilir. Bu sayfa için bir yayımlama çalıştırılmadı. Kapsayıcılar veya bulut hizmetleri gibi diğer hedefler için [Terminal](terminal.md)'de hedefin gerektirdiği seçeneklerle `dotnet publish` çalıştırın.

## Kapsanmayanlar {#not-covered}

Yeni Proje penceresindeki diğer web şablonları, örneğin Microsoft kimliği, Angular veya React olanlar, bu sayfa için çalıştırılmadı.
