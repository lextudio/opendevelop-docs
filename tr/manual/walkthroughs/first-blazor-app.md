<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Blazor ile bir web uygulaması yazın

C# ile ve JavaScript olmadan, kullanıcıya tepki veren bir sayfa yapın.

Bu, IDE’deki **Blazor ile bir web uygulaması yazın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir Blazor uygulaması oluşturun {#create}

"Blazor Web Uygulaması" (Blazor Web App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Örnek sayfalara bakın {#run}

F5 tuşuna basın. Uygulama tarayıcıda açılır. Counter sayfasındaki düğme, Components/Pages/Counter.razor içindeki C# yöntemini çalıştırır.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 3. Bir sayfa ekleyin {#page}

Programı Shift+F5 ile durdurun. Components/Pages klasöründe Greeting.razor adlı boş bir dosya oluşturun ve içine bu satırları yazın:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind, metin kutusunu değişkene iki yönde bağlar.

## 4. Sayfaya bir bağlantı ekleyin {#link}

Components/Layout/NavMenu.razor dosyasını açın ve bu satırları \</nav> üstüne ekleyin:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

F5 tuşuna basın, Greeting sayfasını seçin ve bir ad yazın. Alttaki metin bastığınız her tuşla değişir.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için Counter.razor dosyasında currentCount++ bulunan satırın solundaki kenar boşluğuna tıklayın. F5 tuşuna basın ve Counter sayfasındaki düğmeye tıklayın: program bu satırda durur. F5 devam eder.

## Daha fazla bilgi {#read-more}

- [Web projects](../../../manual/web-projects.md)
