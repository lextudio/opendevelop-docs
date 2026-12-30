<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# İlk web sayfanız

Küçük bir web sunucusu yazın ve sayfasını tarayıcıda açın.

Bu, IDE’deki **İlk web sayfanız** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir web projesi oluşturun {#create}

"ASP.NET Core Empty" seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Sayfayı yazın {#write}

"Projeler" panelinden Program.cs dosyasını açın. app.MapGet satırını bununla değiştirin:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Programı çalıştırın {#run}

F5 tuşuna basın. Web sunucusu başlar ve sayfanız tarayıcıda açılır.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. İkinci bir adres ekleyin {#address}

Programı Shift+F5 ile durdurun ve app.Run satırının üstüne bu satırı ekleyin:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

F5 tuşuna yeniden basın ve tarayıcıdaki adresin sonuna /time ekleyin. Sayfa her yüklendiğinde yeni saati gösterir. Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [Web projects](../../../manual/web-projects.md)
