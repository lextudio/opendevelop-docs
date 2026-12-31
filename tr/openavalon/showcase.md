---
title: OpenAvalon vitrini
description: WPF ve Windows Forms'un açık kaynaklı dağıtımı OpenAvalon ile oluşturulmuş, IDE ve iş akışı tasarımcısı gibi gerçek uygulamalar.
---

# OpenAvalon vitrini

Bu uygulamalar OpenAvalon kullanır. İkisi de Windows için WPF programı olarak başladı ve ikisi de açık kaynaklıdır; bu yüzden bunu nasıl yaptıklarını okuyabilirsiniz.

| Uygulama | Nedir | Önceden | OpenAvalon ile |
|---|---|---|---|
| [OpenDevelop](#opendevelop) | C# ve .NET için bir IDE | Windows için SharpDevelop | Windows, macOS ve Linux |
| [Rehosted Workflow Designer](#rehosted-workflow-designer) | İş akışları için bir tasarımcı | Windows için .NET Framework 4.5.2 | Linux, macOS ve Windows için .NET 10 |

## OpenDevelop {#opendevelop}

[OpenDevelop](/tr/), LeXtudio tarafından geliştirilen ve SharpDevelop'u sürdüren IDE'dir. SharpDevelop yalnızca Windows'ta çalışıyordu. OpenAvalon ile aynı tür WPF arabirimi Windows, macOS ve Linux'ta çalışır: yerleştirme, kod düzenleyicisi, tasarımcılar, hata ayıklayıcı, terminal ve birçok araç penceresi.

![WPF tasarımcısıyla OpenDevelop](../../manual/images/designer.png)

Aynı zamanda OpenAvalon'un en büyük sınamasıdır: [kendi testleri gerçek IDE'yi başlatır ve onu sürer](../ui-framework/openavalon.md#used-every-day-by-a-large-program).

[Özellikler](../features/README.md) · [Kaynak kodu](https://github.com/lextudio/OpenDevelop)

## Rehosted Workflow Designer {#rehosted-workflow-designer}

Andrei Oros'un [Rehosted Workflow Designer](https://github.com/orosandrei/Rehosted-Workflow-Designer) projesi, Windows Workflow Foundation için bir tasarımcının kendi uygulamanıza nasıl konacağını gösterir. 2014'teki özgün sürüm .NET Framework ve Windows gerektirir. Aralık 2026'da yazarı onu, iş akışı çalışma zamanı olarak [CoreWF](https://github.com/UiPath/CoreWF) kullanarak .NET 10 ve OpenAvalon'a taşıdı.

![Bir akış çizelgesindeki kesme noktasında durmuş Rehosted Workflow Designer](/openavalon/showcase/rehosted-workflow-designer.png)

*Resim: Andrei Oros, projenin deposundan, [MIT Lisansı](https://github.com/orosandrei/Rehosted-Workflow-Designer/blob/master-crossplatform/License.txt).*

- **Öncekinden fazlası:** yeni sürüm bir iş akışında kesme noktaları, tek adımlar ve çağrı yığınıyla hata ayıklayabilir. Özgün sürüm yapamıyordu.
- **Açık kaynak yardımcı olur:** Microsoft'un kendi iş akışı tasarımcısı hiç taşınmadı. Bu, [OpenDevelop eklentilerindeki](https://github.com/lextudio/opendevelop-addins) tasarımcıya dayanır.
- **Nerede çalışır:** yazarının projenin açıklamasında belirttiği gibi Linux, macOS ve Windows.

[Kaynak kodu](https://github.com/orosandrei/Rehosted-Workflow-Designer) · [Windows sürümünden nelerin değiştiği](https://github.com/orosandrei/Rehosted-Workflow-Designer#differences-from-master-windows)

## Uygulamanızı gösterin {#show-your-application}

OpenAvalon kullanıyor musunuz veya bir programı ona mı taşıyorsunuz? Bu sayfaya daha fazla uygulama ekleyen pull request'ler, henüz bitmemiş çalışmalar için de memnuniyetle karşılanır.

[Belge deposundaki](https://github.com/lextudio/opendevelop-docs) [bu sayfayı](https://github.com/lextudio/opendevelop-docs/blob/master/openavalon/showcase.md) düzenleyin ve şunları belirtin:

- uygulamanın ne olduğunu, bağlantısıyla birlikte
- daha önce neyde çalıştığını ve OpenAvalon ile hangi sistemlerde denediğinizi
- biliyorsanız henüz neyin çalışmadığını

`public/openavalon/showcase/` içine gösterebileceğimiz bir resim ekleyebilirsiniz. İngilizce yeterlidir; metni Çinceye çeviririz.

Pull request açmayı tercih etmiyorsanız aynı bilgilerle [bir issue açın](https://github.com/lextudio/openavalon/issues).

Kendi WPF programınızı taşımak için [WPF veya Windows Forms programını taşıma](../ui-framework/migrating.md) sayfasıyla başlayın.
