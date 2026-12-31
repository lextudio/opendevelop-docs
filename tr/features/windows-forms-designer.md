---
title: 'Windows, macOS ve Linux için Windows Forms tasarımcısı'
description: macOS ve Linux'ta da çalışan ücretsiz, açık kaynaklı bir görsel Windows Forms tasarımcısı. Denetimleri bir forma sürükleyin ve kodu Designer.cs dosyasında tutun.
---

# Windows, macOS ve Linux için Windows Forms tasarımcısı

OpenDevelop'un Windows Forms için görsel bir tasarımcısı vardır. Formun `.Designer.cs` dosyasını okur ve yazar; bu yüzden kendine ait bir biçimi yoktur.

![Tasarımcıda yeni bir düğme seçili bir form ve düğmenin özellikleri](../../manual/images/designer-properties.png)

## Neler yapabilirsiniz {#what-you-can-do}

- Denetimleri **Araç Kutusu** panelinden bir forma sürükleyin.
- Onları **Özellikler** panelinde değiştirin; her değişiklik `InitializeComponent` içinde bir kod satırı olur.
- Olaylar listesinden olay işleyicileri ekleyin.
- Yazı tipini, boyutunu ve stillerini tek bir yerde ayarlayın.
- Projenin kaynaklarından bir resim seçin. Form onu derleme yapmadan gösterir.
- Denetimleri kapsayıcılar ve formlar arasında taşıyın ve yapıştırın.
- Bir `ToolTip` veya `ErrorProvider` bileşeninin bir denetime verdiği metni ayarlayın.

Adımlar el kitabındaki [Görsel tasarımcılar](../manual/designers.md#windows-forms) bölümündedir; nelerin hangi sistemde denendiği de orada belirtilir.

## macOS ve Linux'ta {#on-macos-and-linux}

Microsoft'un Windows Forms'u yalnızca Windows'ta çalışır. macOS ve Linux'ta tasarımcı, Windows Forms'u orada çalıştıran açık kaynaklı bir çerçeve olan OpenAvalon'u kullanan bir proje gerektirir. Birçok program için bu, proje dosyasında tek bir satırdır. Daha fazla çalışma isteyen noktaları da listeleyen [Bir Windows Forms programını taşıma](../ui-framework/migrating.md#windows-forms) sayfasına bakın.

![Örnek programın formu macOS'ta tasarım görünümünde](../../ui-framework/images/winforms-after.png)

## Bilinmesi gerekenler {#good-to-know}

Bir değişiklik yalnızca kendi deyimlerine, Visual Studio'nun yazdığı sırayla dokunur. Var olan bir formda denemeden önce çalışmanızı commit edin.

Sırada: [OpenDevelop'u yükleyin](../manual/installation.md).
