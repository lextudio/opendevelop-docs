# AWS Lambda

AWS Lambda eklentisi, AWS komut satırı aracının (`aws`) durumunu gösterir, Lambda işlevlerinizi ve günlüklerini listeler ve bir projeyi Lambda'ya dağıtır. `aws` ve `dotnet lambda` için bir ön uçtur: ikisini de içermez ve asla bir parola, anahtar veya belirteç istemez ya da saklamaz.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Önce gerekenler {#what-you-need-first}

- Oturum açılmış (örneğin `aws sso login` ile) ve varsayılan bölgesi olan [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html). Eklenti `aws` komutunu `PATH` içinde ve olağan yükleme klasörlerinde arar.
- Dağıtım için **Amazon.Lambda.Tools** genel aracı (`dotnet tool install -g Amazon.Lambda.Tools`), işlev için var olan bir IAM rolü ve güvenilen klasör olarak açtığınız bir proje. Lambda, kullanım ücretsiz kota içinde kalsa bile ücretli bir hizmettir.

## OpenDevelop'a aws'nin yerini bildirin {#tell-opendevelop-where-aws-is}

`aws` eklentinin bakmadığı bir yerde yüklüyse **Araçlar > Seçenekler > Araçlar > AWS Lambda** altında seçin. Sayfa otomatik aramanın ne bulduğunu gösterir. Seçtiğiniz dosya tek başına kullanılır: yoksa pencere bunu söyler.

## İşlevlerinize bakın {#look-at-your-functions}

1. **Araçlar > AWS Lambda...** komutunu seçin. Pencere `aws` sürümünü, hesabı, bölgeyi ve kim olarak oturum açtığınızı gösterir.
2. Kimlik yoksa **Sign In (SSO)...** komutunu seçin. **Terminal** panelinde `aws sso login` çalıştırır.
3. Liste bölgenin Lambda işlevlerini gösterir. Çalışma zamanını, durumunu, belleğini ve ARN'sini görmek için birini seçin; günlüğünün son bir saatini **Çıktı** penceresine yazdırmak için **Logs** veya **Copy ARN** kullanın.

`aws` eksik izin gibi bir hata bildirdiğinde pencere iletisini altta gösterir.

## Bir projeyi dağıtma {#deploy-a-project}

**Projeler** panelinde bir proje seçin ve **Araçlar > Deploy to Lambda...** komutunu seçin. Eklenti bir işlev adı, bir bölge ve IAM rolünün **adını** (ARN'sini değil) ister, tam `dotnet lambda deploy-function` komutunu ve kullanacağı hesabı gösterir ve siz onayladıktan sonra **Terminal** panelinde çalıştırır. Eklenti rolü oluşturmaz ve sonucu görmez: sonrasında **Yenile** komutunu seçin.

## Neler denendi {#what-was-tried}

Pencere, işlev listesi, günlükler ve hata satırı OpenDevelop 6.0'da macOS'ta, sabit yanıtlar veren sahte bir `aws` ile denendi. Gerçek `aws` ve `dotnet lambda` çıktısı **denetlenmedi**: makinede yüklü değillerdi, bu yüzden ayrıştırma AWS belgelerine dayanır. **Deploy to Lambda...** AWS'ye karşı çalıştırılmadı. Windows ve Linux denenmedi.
