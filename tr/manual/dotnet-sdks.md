# .NET çalışma zamanı ve .NET SDK

OpenDevelop .NET'i iki ayrı rolde kullanır. Bu sayfa bunları açıklar; böylece bir sorunun hangi yüklemeden geldiğini bilirsiniz. SDK seçmek için [OpenDevelop'u yükleme](installation.md#choose-the-net-sdk) sayfasına bakın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Var olan bir projenizi açın](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Çalışma zamanı IDE'yi çalıştırır {#the-runtime-runs-the-ide}

OpenDevelop'un kendisi bir .NET programıdır. .NET 11 çalışma zamanı gerektirir ve o çalışma zamanını başlarken seçer. Bu seçim yalnızca IDE'nin nasıl çalışacağına karar verir. Projelerinizin nasıl derleneceğine karar vermez.

## SDK projelerinizi derler {#the-sdk-builds-your-projects}

Geri yükleme, derleme, çalıştırma, hata ayıklama ve test **Araçlar > Seçenekler > Genel > .NET SDK** altında seçilen SDK'yı kullanır. Hiçbirini seçmediyseniz OpenDevelop birlikte başladığı .NET yüklemesinin SDK'sını kullanır.

OpenDevelop bir derleme başarısız olduğunda başka bir SDK aramaz. Bir proje daha yeni bir SDK gerektiriyorsa seçeneklerden birini seçin; seçimin yapıldığı tek yer orasıdır. `DOTNET_ROOT` gibi ortam değişkenleri de onu geçersiz kılmaz.

## İkisi neden ayrı tutulur {#why-the-two-are-kept-apart}

Bir derleme baştan sona tek bir SDK kullanır. Tek bir derlemede iki yüklemenin bölümleri karıştığında MSBuild, `MSB4018` veya `MSB4216` gibi nedenin yakınını bile göstermeyen hatalarla başarısız olabilir. Derlemeyi seçili SDK'da tutmak bunu önler ve OpenDevelop'taki bir derlemenin aynı SDK ile `dotnet build` gibi davranmasını sağlar.
