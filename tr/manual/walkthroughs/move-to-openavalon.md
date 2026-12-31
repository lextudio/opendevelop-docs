<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir WPF veya Windows Forms programını her sistemde çalıştırın

Bir programı Microsoft'un WPF veya Windows Forms'undan OpenAvalon'a taşıyın. Birçok program için tek bir satır yeterlidir.

Bu, IDE’deki **Bir WPF veya Windows Forms programını her sistemde çalıştırın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Programı hazırlayın {#prepare}

Geri dönebilmek için çalışmanızı commit edin. Proje SDK stilinde olmalı ve .NET 10 veya .NET 11'i hedeflemelidir. Daha eski bir programı önce Windows'ta yükseltin ve hâlâ çalıştığını denetleyin. Ardından bu adımı tamamlandı olarak işaretleyin.

## 2. Bir satırı değiştirin {#line}

Çözümü açın. "Projeler" panelinde projeye sağ tıklayın ve "Proje Dosyasını Düzenle" seçeneğini belirleyin. İlk satırı bununla değiştirin, başka hiçbir şeyi değiştirmeyin ve dosyayı kaydedin:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.243">
```

## 3. Derleyin {#build}

Ctrl+Shift+B tuşuna basın. İlk derleme OpenAvalon'u indirir. XAML'niz ve kodunuz olduğu gibi kalır. Derleme bir hata bildirirse hatayı son adımdaki kılavuzda arayın. Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Tasarıma bakın {#design}

Bir pencere veya form açın. Tasarım görünümü onu macOS ve Linux'ta da gösterir. Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Programı çalıştırın {#run}

F5 tuşuna basın ve her pencereyi deneyin. Mümkünse programı ikinci bir sistemde de deneyin.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 6. Devam edin {#more}

Kılavuz, daha fazla çalışma gerektiren konuları listeler; örneğin doğrudan Windows'a yapılan çağrılar ve başka şirketlerin denetimleri.

[Kılavuzu aç](../../ui-framework/migrating.md)

## Daha fazla bilgi {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
