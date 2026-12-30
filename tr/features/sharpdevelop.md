---
title: 'Güncel .NET için SharpDevelop: OpenDevelop''ta neler değişti'
description: OpenDevelop, SharpDevelop'u güncel .NET üzerinde, Windows, macOS ve Ubuntu'da sürdürür. Nelerin kaldığını, nelerin yenisiyle değiştirildiğini ve geçmeden önce bilmeniz gerekenleri görün.
---

# SharpDevelop'tan gelenler için

OpenDevelop, Temmuz 2026'da kodun bütün geçmişiyle birlikte oluşturulmuş bir SharpDevelop çatalıdır. SharpDevelop'un kendisi artık geliştirilmiyor. Sürüm numaraları devam eder: SharpDevelop 5.1'den sonra OpenDevelop'un ilk sürümü 5.2 oldu.

## Neler kaldı {#what-stayed}

Panelleriyle çalışma alanı, AvalonEdit düzenleyicisi, WPF ve Windows Forms tasarımcıları ve eklentilerle büyüyen bir program. Hâlâ ücretsiz ve açık kaynaklıdır.

## Neler değişti {#what-changed}

| | SharpDevelop 5.1 | OpenDevelop |
|---|---|---|
| Sistemler | Windows | Windows, macOS ve Ubuntu; [diğer Linux dağıtımları](../manual/installation.md#supported-systems) olanaklar ölçüsünde |
| Projeleriniz | .NET Framework | Güncel .NET için SDK stilinde projeler |
| C# ve Visual Basic | NRefactory | Roslyn |
| Hata ayıklayıcı | .NET Framework için kendi hata ayıklayıcısı | .NET için SharpDbg |
| Tasarımcılar | IDE'nin içinde | Kendi işlemlerinde; böylece bir hata IDE'yi durdurmaz |
| Eklenti API'si | AddIn ağacı | [OpenDevelop.Extensibility](../../extensibility/README.md); AddIn ağacı kullanım dışıdır |

## Geçmeden önce {#before-you-switch}

- Bir SharpDevelop projesini önce SDK stiline ve güncel .NET'e taşıyın. OpenDevelop yalnızca [SDK stilindeki projeleri](../manual/projects.md#sdk-style) destekler ve .NET Framework programlarında hata ayıklamaz.
- SharpDevelop için yazılmış bir eklentide değişiklik yapmak gerekir. [AddIn ağacı API'sinden geçiş](../../extensibility/from-addin-tree.md) sayfasına bakın.

[Tarihçe](../../history/README.md) bütün öyküyü anlatır. Sonraki adım: [OpenDevelop'u yükleyin](../manual/installation.md).
