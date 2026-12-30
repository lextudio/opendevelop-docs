<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir web API'si yazın

Başka programların isteklerini JSON ile yanıtlayın ve bir istekte hata ayıklayın.

Bu, IDE’deki **Bir web API'si yazın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir web API'si oluşturun {#create}

"ASP.NET Core Web API'si" (ASP.NET Core Web API) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Bir adres ekleyin {#write}

"Projeler" panelinden Program.cs dosyasını açın ve app.Run satırının üstüne bu satırı ekleyin:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Süslü ayraç içindeki bölüm adresten alınır, döndürdüğünüz değer ise JSON'a dönüşür.

## 3. Deneyin {#run}

F5 tuşuna basın. "Terminal" paneli sunucunun adresini gösterir, örneğin `http://localhost:5241`. Adresi, sonuna /hello/Ada ekleyerek tarayıcıda açın. Yanıtta bir selamlama ve saat vardır.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. Bir istekte hata ayıklayın {#breakpoint}

Programı çalışır durumda bırakın. Kendi satırınızda new sözcüğüne tıklayın ve oraya bir kesme noktası koymak için F7 tuşuna basın. Adresi tarayıcıda yeniden yükleyin: program durur ve "Yerel Değişkenler" paneli adı gösterir. F5 yanıtı gönderir.

## 5. API'yi başkalarına tanımlayın {#openapi}

Program çalışırken tarayıcıda /openapi/v1.json adresini açın. Bu belge bütün adresleri parametreleriyle birlikte listeler ve başka araçlar onu okuyabilir. Adı .http ile biten dosyada örnek istekler vardır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## Daha fazla bilgi {#read-more}

- [Web projects](../../../manual/web-projects.md)
