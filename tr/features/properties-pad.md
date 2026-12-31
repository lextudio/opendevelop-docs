---
title: 'Windows, macOS ve Linux''ta WPF ve Windows Forms için özellik düzenleyicileri'
description: Ücretsiz OpenDevelop IDE'sinde WPF pencereleri ve Windows Forms formları için yazı tiplerini, renkleri, gradyanları, boyutları ve kenar boşluklarını değerleri elle yazmadan ayarlayın.
---

# WPF ve Windows Forms için özellik düzenleyicileri

OpenDevelop'un **Özellikler** paneli, bir tasarımda seçtiğiniz öğe hakkında neleri değiştirebileceğinizi gösterir. 6.0.0'dan itibaren yazı tipleri, renkler ve yerleşim için burada kendi düzenleyicileri vardır. Bir WPF penceresi ve bir Windows Forms formu için aynı görünürler.

## Neler yapabilirsiniz {#what-you-can-do}

- **Yazı tipi:** aileyi, boyutu ve stilleri [tek bir yerde](../manual/designers.md#font-area) seçin.
- **Renk:** bir renk seçin veya [özelliğin altında](../manual/designers.md#brush-area) sayılarını yazın. Tasarım bunu hemen gösterir.
- **Gradyan:** bir WPF öğesine birkaç renkli bir fırça verin ve renkleri bir çubukta taşıyın.
- **Boyut ve konum:** iki sayıyı da [tek satıra](../manual/designers.md#layout-area) yazın. WPF'de konum yerine hizalama düğmeleri vardır.
- **Kenar boşluğu ve iç boşluk:** her kenar için bir kutu kullanın veya dördünü birden ayarlamak için tek bir kutuya `8,4` yazın.
- **Olaylar:** bir olayın yanına bir işleyici adı yazın; tasarımcı [yöntemi yazar](../manual/designers.md#event-names).

Tek bir **Geri Al** tek bir değişikliği geri alır.

## Kodunuza ne olur {#what-becomes-of-your-code}

Panelin kendine ait bir biçimi yoktur. Bir WPF penceresindeki değişiklik, XAML'de bir öznitelik veya öğedir. Bir formdaki değişiklik, adlandırılmış bir renk için aşağıdaki gibi, `InitializeComponent` içinde bir satırdır:

```csharp
ok.BackColor = System.Drawing.SystemColors.Highlight;
```

## Bilinmesi gerekenler {#good-to-know}

- Windows Forms'un renkleri düz renk olduğu için bu düzenleyicide gradyanları veya resimleri yoktur.
- Microsoft'un WPF ve Windows Forms'u için tasarım görünümü yalnızca Windows'ta çalışır. macOS ve Linux'ta projenin [OpenAvalon](../ui-framework/migrating.md) kullanması gerekir.
- Bu düzenleyicileri Apple silicon işlemcili macOS'ta 6.0.0'ın bir test sürümüyle denedim. El kitabı [nelerin denendiğini ve nelerin denenmediğini](../manual/designers.md#brush-area) belirtir.

Ayrıca [WPF tasarımcısı](wpf-designer.md) ve [Windows Forms tasarımcısı](windows-forms-designer.md) sayfalarına bakın. Sırada: [OpenDevelop'u yükleyin](../manual/installation.md).
