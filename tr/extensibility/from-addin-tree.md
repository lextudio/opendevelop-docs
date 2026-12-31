# AddIn ağacı API'sinden geçiş

5.9.8 sürümüne kadar OpenDevelop eklentileri SharpDevelop'tan devralınan API'yi kullanıyordu: `AbstractMenuCommand` gibi sınıfları AddIn ağacına yerleştiren, elle yazılmış bir `.addin` dosyası. OpenDevelop 6.0.0 bunun yerine `OpenDevelop.Extensibility` getirir ve eski API'yi kullanım dışı bırakır.

Kullanım dışı, bu sınıfların 6.0.0'da hâlâ var olduğu ve onları kullandığınız yerde derleyicinin `OD0001` uyarısı verdiği anlamına gelir. Onlarla yeni bir eklentiye başlamayın ve var olanları taşımayı planlayın.

Bazı başka eski türler ise artık yoktur. 6.0.0, `ICSharpCode.SharpDevelop` bütünleştirilmiş kodunun ne OpenDevelop'un ne de kendi eklentilerinin kullandığı 49 genel türünü kaldırdı; örneğin kullanılmayan bir NuGet motoru ve eski sınıf modelinin bazı bölümleri. Bunlardan birini kullanan bir eklenti artık 6.0.0'a karşı derlenmez. Bunların doğrudan bir karşılığı yoktur; yapmak istediğiniz işi aşağıdaki tabloda arayın.

## Neyin yerini ne alıyor {#what-replaces-what}

| AddIn ağacı API'si | OpenDevelop.Extensibility |
|---|---|
| Elle yazılmış bir `.addin` dosyası | `[Contribution]` sınıfları; dosyayı derleme oluşturur |
| `AbstractCommand`, `AbstractMenuCommand` | [`Command`](commands.md) |
| `AbstractCheckableMenuCommand`, `ICheckableMenuCommand` | `ToggleCommand` |
| `IMenuItemBuilder` | `DynamicCommandAnchor` |
| `IConditionEvaluator` ve `<Condition>` | `ClientContextKey` ile [`ActivationConstraint`](concepts.md#5-constraints-are-data) |
| `IDoozer` | Doğrudan karşılığı yoktur. `HostContribution` IDE'nin bazı genişletme noktalarını kapsar, yalnızca işlem içinde. |
| IDE ile birlikte başlayan bir komut | `CommandConfiguration` içinde `RunAtStartup` |
| Bir panel | [`ToolWindow`](tool-windows.md) |
| `IDisplayBinding`, `IViewContent` | [`DocumentEditor`](../../extensibility/reference/OpenDevelop.Extensibility.Documents.md#documenteditor) |
| `ICodeCompletionBinding` | [`CompletionSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#completionsource) |
| `ITextAreaToolTipProvider` | [`QuickInfoSource`](../../extensibility/reference/OpenDevelop.Extensibility.Editor.md#quickinfosource) |
| Bir seçenek paneli | [Ayarlar](settings.md) veya kendi sayfanız için `OptionsPage` |

Statik hizmet sınıfları da kullanım dışıdır. `Extensibility` her iki barındırma modelinde de çalışır. IDE işleminde çalışan ve elinde `Extensibility` bulunmayan kod, kullanım dışı olmayan `SD` hizmet nesnelerini kullanabilir.

| Statik sınıf | Bir eklenti parçasında | İşlem içinde, `Extensibility` olmadan |
|---|---|---|
| `MessageService` | `Extensibility.Shell().ShowPromptAsync` | `SD.MessageService` |
| `PropertyService` | `Extensibility.Settings()` üzerinden okunan bir `Setting` | `SD.PropertyService` |
| `FileService` | `Extensibility.Documents()` | `SD.FileService` |
| `ProjectService` | `Extensibility.Workspaces()` | `SD.ProjectService` |
| `BuildProject`, `Build` ve diğer derleme komutları | `Workspaces().BuildAsync`, `RebuildAsync` veya `CleanAsync` | `SD.BuildService` |
| `Execute`, `ExecuteWithoutDebugger` | `Workspaces().DebugAsync` veya `RunAsync` | `SD.Debugger` |

## İki adımda taşıyın {#move-in-two-steps}

Her şeyi bir seferde yeniden yazmanız gerekmez.

1. **Önce katkıları değiştirin.** `.addin` dosyasını ve komut sınıflarını değiştirin ve `ExtensionConfiguration` içinde `RequiresInProcessHosting = true` ayarlayın. Eklenti o zaman hâlâ IDE işleminde çalışır; var olan kodunuz orada IDE'nin hizmetlerini kullanabilir.
2. **Sonra IDE işleminden çıkın.** IDE hizmetlerine yapılan çağrıları `Extensibility` ile değiştirin ve `RequiresInProcessHosting` değerini kaldırın. Yalnızca işlem içinde çalışan bir şeye gereksiniminiz varsa bu adımı atlayın.

## Nelere dikkat edilmeli {#what-to-watch-for}

- **İş parçacıkları:** `ExecuteCommandAsync` bir arka plan iş parçacığında çalışır. Eski komutlar kullanıcı arabirimi iş parçacığında çalışıyordu. IDE'nin kendi nesneleri üzerinde çalışan işlem içi komutlar `MainThreadCommand` sınıfından türeyebilir.
- **Kullanıcı kısayolları:** bir kullanıcının değiştirdiği kısayol, komutun tam sınıf adına bağlıdır. Kısayolu korumak için bu adı koruyun.
- **Öğe kimlikleri:** diğer eklentiler öğelerini sizinkilerin yanına yerleştiriyorsa eski kimliği `ItemId` ile koruyun.
- **Kimlik:** eski bildirimin kimliğini `ExtensionMetadata` öğesinin ilk argümanı olarak koruyun; böylece kullanıcılar ikinci bir eklenti değil, bir güncelleştirme alır.
- **IDE'nin eski sürümleri:** taşınan eklenti 5.9.8 veya daha eski sürümlerde çalışmaz. Bu kullanıcılar için son eski yayınınızı erişilebilir bırakın.
