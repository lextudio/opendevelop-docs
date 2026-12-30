<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Basit bir eklenti yazın

OpenDevelop'un "Araçlar" menüsüne kendi komutunuzu ekleyin.

Bu, IDE’deki **Basit bir eklenti yazın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Eklenti projesini oluşturun {#create}

"OpenDevelop Extension" seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Komuta bakın {#look}

"Projeler" panelinden HelloCommand.cs dosyasını açın. \[Contribution\], sınıfın IDE'ye bir şey eklediğini derlemeye bildirir. CommandConfiguration komutun adını ve menüsünü içerir. ExecuteCommandAsync, kullanıcı komutu seçtiğinde çalışır.

## 3. İletiyi değiştirin {#change}

ExecuteCommandAsync içinde "Hello from" yerine kendi metninizi yazın.

## 4. Eklentiyi deneyin {#run}

F5 tuşuna basın. Eklentinizi içeren ve kendi ayarları olan ikinci bir OpenDevelop başlar. Onun "Araçlar" menüsünden komutunuzu seçin.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 5. Eklentide hata ayıklayın {#breakpoint}

Kesme noktası koymak için "string document" ile başlayan satırın solundaki kenar boşluğuna tıklayın ve ikinci OpenDevelop'ta komutunuzu yeniden seçin. Birincisi nerede durduğunu gösterir.

## 6. Devam edin {#more}

Kılavuz, araç pencerelerinin, seçeneklerin, düzenleyici işlevlerinin ve birkaç dilde metnin nasıl ekleneceğini ve eklentinizin nasıl yayımlanacağını gösterir.

[Kılavuzu aç](../../../extensibility/getting-started.md)
