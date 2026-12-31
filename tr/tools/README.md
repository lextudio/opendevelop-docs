---
title: 'OpenDevelop araçları: IDE üzerine kurulu bağımsız uygulamalar'
description: OpenWharf, OpenDecompile ve OpenProbe, IDE olmadan tek bir OpenDevelop uzantısını çalıştıran tek amaçlı uygulamalardır. Bu sayfa her birinin ne olduğunu ve ne durumda olduğunu söyler.
---

# Bağımsız araçlar {#standalone-tools}

OpenWharf, OpenDecompile ve OpenProbe her biri tek bir iş için küçük uygulamalardır. Her biri IDE'de de yüklenen bir OpenDevelop eklentisidir; kendi adı, simgesi ve yalnızca gereksinim duyduğu pencerelerle tek başına başlatılır. IDE'ye gereksiniminiz yoktur ve uygulamalar onunla ayar paylaşmaz.

| Uygulama | Ne yapar |
|---|---|
| [OpenWharf](openwharf.md) | Kapsayıcıları, görüntüleri, birimleri ve ağları yönetir ve Dockerfile ile Compose dosyalarını düzenler |
| [OpenDecompile](opendecompile.md) | ILSpy'daki gibi .NET bütünleştirilmiş kodlarını açar ve C# olarak okur |
| [OpenProbe](openprobe.md) | Bir .NET programının profilini çıkarır, yığın anlık görüntüleri ve bellek dökümleri alır ve yakalamaları açar |

## Bu uygulamaların durumu {#state-of-these-apps}

Bu uygulamalar yenidir ve onları yalnızca yerelde çalıştırdım:

- Yalnızca Apple silicon işlemcili macOS'ta derlenip denendiler. Windows ve Linux denenmedi.
- Henüz hiçbir yayın onları derlemiyor ve indirilecek bir şey yok. Bu değiştiğinde bu sayfa bunu belirtecek.
- Her uygulama kendi .NET çalışma zamanını taşıdığından bir derleme açılmış halde yaklaşık 180-200 MB'dir. Sıkıştırılmış halde yaklaşık 50 MB'dir.

Aynı özellikler OpenDevelop 6.0'da eklenti olarak vardır. [Dockerfile vurgulama ve tamamlama](../manual/dockerfile.md), [OpenDevelop'u ILSpy yerine kullanma](../manual/ilspy.md) ve [Ek eklentiler](../manual/extra-addins.md) sayfaları onları orada anlatır.

## Nasıl yapıldıkları {#how-they-are-made}

Bu türden bir uygulama, uygulamayı, simgesini ve gösterdiği IDE parçalarını adlandıran bir ürün dosyasıyla OpenDevelop penceresi ve eklenti yükleyicisidir. Özellikler, IDE'nin yüklediği aynı uzantıdan gelir. Tasarım [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) dosyasındadır ve deneyseldir. Her uygulamanın Hakkında kutusu ana uygulaması olarak OpenDevelop'u adlandırır.
