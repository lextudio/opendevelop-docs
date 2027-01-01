---
description: Windows'ta OpenDevelop'ta C++ ve C++/CLI projelerini açın ve derleyin. Neyin yüklenmesi gerektiği, nasıl denetleneceği ve hata iletilerinin ne anlama geldiği.
---

# C++ projeleri

Windows'ta **C++ Binding** eklentisi C++ projelerini (`.vcxproj`) açar ve derler. Bu sayfa bunun için neyin yüklenmesi gerektiğini, OpenDevelop'un onu nasıl bulduğunu ve bir proje yüklenmediğinde veya derlenmediğinde hatanın nasıl bulunacağını anlatır.

OpenDevelop 6.0.0 veya sonrası ile [eklenti](extra-addins.md) gerekir. C++ projeleri macOS ve Linux'ta açılamaz.

## Gereksinimler {#what-you-need}

| Çözümünüzün içerdiği | Visual Studio Installer ile yükleyin |
|---|---|
| Yalnızca C#, Visual Basic veya F# projeleri | Hiçbir şey. .NET SDK yeterlidir |
| Bir C++ projesi | **Desktop development with C++** iş yükü |
| Bir C++/CLI projesi (`/clr` ile derlenen) | Aynı iş yükü ve C++ derleme araçları sürümünüz için **C++/CLI support** tek bileşeni |

Hem Visual Studio'da hem de daha küçük olan **Build Tools for Visual Studio**'da bunlar vardır. OpenDevelop onları birlikte getirmez. Microsoft ikisini de [indirme sayfasında](https://visualstudio.microsoft.com/downloads/) kendi [lisans koşullarıyla](https://visualstudio.microsoft.com/license-terms/) sunar. C++/CLI kitaplığı kullanan .NET 11 için bir C# projesinde bile yalnızca Build Tools yeterlidir. Sonradan bir şey eklemek için [Visual Studio'yu değiştirme](https://learn.microsoft.com/visualstudio/install/modify-visual-studio) sayfasına bakın.

Ardından **Dosya > Yeni > Çözüm** komutunu seçin ve `C++` arayın. Şablonlar **C++ Console Program**, **C++ Static Library** ve **C++/CLI Class Library**'dir. Yeni proje kaynak dosyasıyla, `main.cpp` veya `MyClass.cpp` ile açılır.

C ve C++ dosyaları renklerini eklentiden alır. Yazarken tamamlama ve sorunlar için **C++ Clang tools for Windows** tek bileşenini veya LLVM'i de yükleyin: eklenti o zaman onların dil sunucusu `clangd`'yi kullanır. Bundan sonra OpenDevelop'u yeniden başlatın. `clangd` olmadan tamamlama yoktur, hatalar yalnızca derlemeden sonra görünür ve OpenDevelop nedenini söylemez.

## Nasıl çalışır {#how-it-works}

Bir `.vcxproj` dosyası yalnızca C++ derleme araçlarıyla gelen kural dosyalarını içeri aktarır. Onlar olmadan OpenDevelop projeyi okuyamaz bile. Bu yüzden derleme başlatmamış olsanız da açılmaz.

| Proje | Onu derleyen |
|---|---|
| C++ projesi | C++ derleme araçlarının `MSBuild.exe` dosyası |
| Doğrudan veya başkaları aracılığıyla bir C++ projesine başvuran .NET projesi | Aynı `MSBuild.exe`, çünkü derleme C++ projesini de okur |
| Aynı çözümdekiler dahil diğer her .NET projesi | **Araçlar > Seçenekler > .NET SDK** altında seçtiğiniz .NET SDK veya [bunu seçtiyseniz](installation.md#build-tools) Visual Studio'nun MSBuild'i |

Yani bir C++ projesine başvuran bir C# projesi, seçeneklerdeki .NET SDK ile derlenmeyebilir. Aynı nedenle `dotnet build` onun için başarısız olur.

OpenDevelop, bilgisayarınızdaki yüklemeleri Visual Studio Installer'ın bir programı olan `vswhere`'a sorar. Varsayılan olarak gereken her şeye sahip en yenisini alır. Yayın sürümü önizlemeden önce gelir. **Araçlar > Seçenekler > .NET SDK** altından birini veya bir klasörü de seçebilirsiniz; [Windows'ta Build Tools](installation.md#build-tools) bölümüne bakın. Eklenti, OpenDevelop 6.0.1 veya sonrasıyla bu seçime uyar.

## Hatayı bulma {#find-the-fault}

Bu denetimleri sırayla yapın. Komutlar PowerShell içindir.

### 1. Bir yükleme var mı? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Bu, bütün yüklemelerin klasörlerini listeler. Liste boşsa veya `vswhere.exe` yoksa Visual Studio Installer ile hiçbir şey yüklenmemiştir. Başka bir bilgisayardan kopyalanan bir klasör bulunmaz.

### 2. C++ derleme araçları var mı? {#check-the-tools}

Listeden bir klasörü ilk satıra koyun:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

Üçünün de en az bir yükleme için `True` demesi gerekir. Aksi takdirde Visual Studio Installer'da **Desktop development with C++** iş yükünü ekleyin.

### 3. C++/CLI var mı? {#check-cpp-cli}

Yalnızca `/clr` ile derlenen projeler için:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Diğer platformlar için `x64` yerine `x86` veya `arm64` yazın. Yol, C++ derleme araçlarının sürümünü içerir. Birkaç sürümünüz varsa dosya, projenizi derleyen sürüm için gereklidir.

### 4. Proje OpenDevelop dışında derleniyor mu? {#build-outside}

Aynı projeyi aynı programla derleyin:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

İkinci satır, C++ projesine başvuran bir C# projesi içindir.

- **Burada da başarısız oluyor:** hata projede veya yüklü araçlardadır. İleti diğer araçlardaki ile aynıdır; bu yüzden onu arayabilirsiniz.
- **Burada çalışıyor ama OpenDevelop'ta çalışmıyor:** lütfen **Çıktı** panelinin metniyle birlikte [bildirin](https://github.com/lextudio/OpenDevelop/issues).

### 5. Bir şey yükledikten sonra {#after-an-installation}

Çözümü kapatıp yeniden açın. OpenDevelop daha önce araç bulamadıysa yeniden arar; bu yüzden yeniden başlatmanız gerekmez. Zaten bir yükleme bulduysa onu kullanmaya devam eder: sonradan yüklediğiniz daha yeni bir Visual Studio'yu kullanmak için OpenDevelop'u yeniden başlatın veya [seçeneklerden seçin](installation.md#build-tools).

## İletiler {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

Proje yüklenmedi. OpenDevelop, C++ derleyicisine, kural dosyalarına ve `MSBuild.exe` dosyasına sahip bir yükleme bulamadı.

1. **Desktop development with C++** iş yükünü Visual Studio Installer ile yükleyin.
2. Çözümü yeniden açın.
3. İleti geri gelirse [birinci](#check-the-installation) ve [ikinci denetimi](#check-the-tools) yapın.

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

C++ derleme araçları vardır, ancak derlediğiniz platform için `/clr` bölümü eksiktir.

1. Visual Studio Installer'da **Modify** ve ardından **Individual components** seçeneklerini seçin.
2. `C++/CLI` arayın ve C++ derleme araçları sürümünüz için olan desteği seçin.
3. Yeniden derleyin. İleti geri gelirse [üçüncü denetimi](#check-cpp-cli) yapın. Yoldaki sürüme bakın.

### MSB4278 {#msb4278}

Bu, içeri aktarılan bir dosyanın var olmadığını ve bir Visual Studio bileşeninin parçası gibi göründüğünü söyler. .NET SDK bir C++ projesini okumaya çalıştı. Bir C++ projesi veya ona başvuran bir proje için `dotnet build` kullandığınızda bunu görürsünüz. [Dördüncü denetimdeki](#build-outside) gibi `MSBuild.exe` kullanın.

OpenDevelop'un kendisinde görünüyorsa 6.0.0 veya sonrasını kullandığınızı denetleyin.

### NETSDK1145 {#netsdk1145}

Bu, .NET SDK'nın bir paketinin eksik olduğunu söyler. Bir C++ projesinde olağan neden platformdur: platform olmadan C++ projesi Win32 projesi sayılır ve .NET SDK'da bunun için böyle bir paket yoktur. Platformu belirtin, örneğin `-p:Platform=x64`.

OpenDevelop platformu kendisi belirtir. İletiyi orada görüyorsanız veya platformla birlikte de sürüyorsa ikinci bir neden arayın: Microsoft, C++/CLI projelerinde bunun sıklıkla Visual Studio'dakinden daha yeni bir .NET SDK'dan kaynaklandığını söyler. [NETSDK1145 sayfası](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) ne yapılacağını anlatır.

## Neler çalışmaz {#limits}

- C++ projeleri yalnızca Windows'ta çalışır.
- Düz bir C++ programında F5 ile hata ayıklayamazsınız. Ctrl+F5 ile çalıştırın. [Bir C# programının C++ kitaplığında](debugging.md#native-code) hata ayıklayabilirsiniz.
- Yeni bir C++ çözümü, önceki bir sürümle oluşturulduğunu söyleyen bir sekmeyle açılabilir. Yükseltilecek bir şey yoktur: sekmeyi kapatın.
- C++/CLI kitaplıklar içindir. .NET, C++/CLI programlarını desteklemez.
- C# düzenleyicisi, bir C++/CLI kitaplığının türlerini onu ilk kez derledikten sonra tamamlar.

Geliştiriciler, Build Tools 2026 18.11 ve .NET SDK 11.0.100 ile Visual Studio olmadan Windows'ta bir C++/CLI projesine başvuran .NET 11 için bir C# projesini denedi. Derlendi, çalıştı, F5 ile C# kodundaki kesme noktalarında durdu ve C# düzenleyicisi kitaplığın türlerini tamamladı. Daha eski sürümler denenmedi. Ayrıca Debug ve Release'te bir konsol programı ile statik bir kitaplık derlediler, programı çalıştırdılar ve **Hata Listesi**'ndeki derleyici hatalarına çift tıkladılar. `v6.0.0-rc12` yayınının eklentisiyle `clangd` bulunmayan bir bilgisayarda konsol programını derlediler: renkler ve **Hata Listesi** çalıştı. `clangd` dahil bu sayfanın geri kalanı eklentinin kaynağındandır. Kendim denemedim.
