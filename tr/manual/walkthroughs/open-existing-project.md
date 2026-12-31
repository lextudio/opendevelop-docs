<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Var olan bir projenizi açın

Başka bir düzenleyicide yaptığınız çözümü veya klasörü açın, ardından derleyip çalıştırın.

Bu, IDE’deki **Var olan bir projenizi açın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Projeyi açın {#open}

Bir çözüm (.sln veya .slnx) ya da bir proje dosyası seçin. OpenDevelop, SDK stilindeki projelerle çalışır: bunların ilk satırında bir Sdk belirtilir. Daha eski projelerin önce dönüştürülmesi gerekir.

IDE’deki düğme: **Proje/Çözüm Aç**

## 2. Projeye güvenip güvenmediğinize karar verin {#trust}

Bir projeyi derlemek, klasöründeki kodu çalıştırabilir; bu yüzden OpenDevelop önce sorar. Kodun nereden geldiğini biliyorsanız "Klasöre Güven" seçeneğini belirleyin. Kısıtlı Mod'da okuyabilir ve düzenleyebilirsiniz, ancak derleyemez veya çalıştıramazsınız. Kararınızı "Araçlar > Çalışma Alanı Güveni" ile değiştirebilirsiniz. Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Derleyin {#build}

F8 tuşuna basın. Bir sorun varsa "Hata Listesi" panelinde görünür; ilgili yere gitmek için girdiye çift tıklayın. .NET SDK eksikse veya yanlışsa "Araçlar > Seçenekler > .NET SDK" altında başka birini seçin. Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Çalıştırın {#run}

Çözümde birkaç program varsa "Projeler" panelinde başlatılacak olana sağ tıklayın ve "Başlangıç Projesi Olarak Ata" seçeneğini belirleyin. Sonra F5 tuşuna basın.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 5. Ya da bir klasör açın {#folder}

"Dosya > Aç > Klasör Aç", diğer düzenleyicilerde olduğu gibi, çözümü olmayan bir klasörü açar. "Projeler" paneli klasörün dosyalarını gösterir ve .vscode/launch.json içindeki bir Node.js programı veya web sayfası başlatılabilir. Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. Devam edin {#more}

El kitabı çözümler, klasörler ve daha eski projeler hakkında daha fazla bilgi verir.

[El kitabını aç](../projects.md)

## Daha fazla bilgi {#read-more}

- [İlk projeniz](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
