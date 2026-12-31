# Çözüm ve projeleri

`Extensibility.Workspaces()`, açık çözümü okur, değiştirir, derler ve projelerini başlatır. Bütün yollar tam yollardır.

## Okuma {#read}

`GetSolutionAsync` çözümün bir kopyasını döndürür. Çözüm değiştiğinde bu kopya değişmez.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Bir projenin dosyaları, klasörleri, başvuruları, paketleri, başlatma profilleri ve çıktı grupları vardır. Yapılandırması ve platformu etkin olanlardır. Etkin yapılandırma için değerlendirilen herhangi bir MSBuild özelliğini `GetProjectPropertiesAsync` ile okuyun.

Bir dosyanın `CopyToOutputDirectory` gibi öğe meta verileri vardır ve hangi paylaşılan projeden geldiğini belirtir. Çözümün `SolutionConfigurations` değerleri, her projenin hangi yapılandırmasını derlediklerini belirtir.

`ExternalFiles`, bağlantılı dosyalar gibi projenin klasörü dışındaki dosyaları listeler. Bir bütünleştirilmiş kod başvurusu, dosya ipucu yolundan veya projenin yanında bulunduğunda `ResolvedPath` değerine sahiptir; yalnızca derlemenin bulduğu bir çerçeve bütünleştirilmiş kodunda ise bu yoktur. Çözümün ve klasörlerinin `Guid` değerleri vardır ve çözümün `Properties` değeri, `SolutionProperties` ve `ExtensibilityGlobals` bölümlerinin girdilerini tutar. Bir bütünleştirilmiş kod başvurusu `Type` değerini (bütünleştirilmiş kod, COM tür kitaplığı veya yerel bildirim) belirtir; bir çıktı grubu da her dosyanın `Details` bilgisini verir: birincil çıktı olup olmadığı ve çıktı klasörünün altındaki yolu.

`PropertyPages`, bir ayar sayfasının göstereceği özellikleri tanımlar: her sayfanın kategorileri ve özellikleri, her özelliğin türü, bir numaralandırmanın izin verdiği değerler, her yapılandırmaya uygulanıp uygulanmadığı ve proje dosyasında mı yoksa `.user` dosyasında mı tutulduğu vardır. Değerlerin kendisi `GetProjectConfigurationAsync` ile gelir:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

Sayfalar, OpenDevelop'un kendi sayfaları (Uygulama, Derleme, Derleme olayları, İmzalama, Hata Ayıklama, Başvuru yolları) ile Razor SDK'sınınki gibi projenin SDK'sının bildirdiği sayfalardır.

`GetProjectConfigurationAsync`, bir projeyi başka bir yapılandırma, platform veya hedef çerçeveyle değerlendirir. Etkin olan için `null` geçirin:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` ayrıca her özelliğin nasıl yazıldığını ve hangi dosyanın onu ayarladığını söyler: proje dosyası, `.user` dosyası veya içeri aktarılan bir dosya.

`QueryProjectsAsync`, projeler üzerinde bir LINQ sorgusu çalıştırır. `TrackProjectsAsync`, projeler, dosyalar, başvurular veya özellikler değiştiğinde onu yeniden çalıştırır ve sonuç farklı olduğunda size bildirir.

## Değiştirme {#change}

`UpdateAsync` bir değişiklik grubu alır. İlki yapılmadan önce hepsi denetlenir.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Bir grup şunları da yapabilir:

- dosyaları, klasörleri ve projeleri yeniden adlandırmak ve kaldırmak;
- proje dışındaki dosyaları bağlantı olarak eklemek ve öğe meta verilerini ayarlamak;
- projelere, paylaşılan projelere, bütünleştirilmiş kodlara, COM tür kitaplıklarına ve yerel bildirimlere başvuru eklemek ve kaldırmak ve bunların çıktıya kopyalanıp kopyalanmayacağını belirtmek;
- projeler, çözüm klasörleri ve çözüm yapılandırmaları eklemek;
- bir projenin yapılandırmalarını ve platformlarını eklemek ve kaldırmak;
- başlangıç projelerini seçmek;
- başlatma profilleri eklemek, yeniden adlandırmak, kopyalamak, değiştirmek ve kaldırmak.

`SetProperty` her yapılandırmaya uygulanır. `SetConfigurationProperty` tek bir yapılandırmayı veya platformu değiştirir ve diğerlerini olduğu gibi bırakır. `isExpression: true` geçirmediğiniz sürece değer düz metindir; bu seçenek MSBuild'in `$(...)` ifadelerini genişletmesine izin verir:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Her değişiklik, grup uygulanmadan önceki çözüme göre denetlenir. İlk grubun eklediğini değiştirmek için ikinci bir grup kullanın.

Bir paket veya proje başvurusu değiştiğinde gruptan sonra paketler geri yüklenir.

## Derleme ve çalıştırma {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Çözümün tamamı veya başlangıç projeleri için `null` geçirin. `DebugAsync` hata ayıklayıcıyla başlatır. `RebuildAsync` ve `CleanAsync`, `BuildAsync` gibi çalışır.

Bu yöntemler, bir derleme veya hata ayıklama oturumu çalışırken `InvalidOperationException`, kullanıcı klasöre güvenmiyorsa `UnauthorizedAccessException` özel durumunu oluşturur.
