# SharpDevelop, 2000'den 2019'a

## .NET'in bir önizlemesi için bir düzenleyici {#an-editor-for-a-preview-of-net}

Mike Krüger, .NET Framework 1.0'ın herkese açık ilk önizlemesini denerken, 11 Eylül 2000'de #develop olarak da yazılan SharpDevelop'u başlattı. İnsanların edinebileceği bir IDE yoktu; bu yüzden Mike derleyiciyi çalıştırabilen bir düzenleyici yazdı. İlk sürümlerde sözdizimi vurgulama, kod şablonları, proje gezgini ve yapılandırılabilir bir araç menüsü zaten vardı ([Christoph Wille, "Happy Anniversary"][anniversary], [değişiklik günlüğü][changes]).

Mike sonradan projenin üniversite diplomasını birkaç yıl geciktirdiğini yazdı. Başlangıçtan yaklaşık altı ay sonra Christoph Wille projeye sponsor olmayı önerdi ve ekibin lideri oldu ([Mike Krüger, 2008][kruger]). İlk C# ayrıştırıcısına Andrea Krüger katkıda bulundu (Lex Li, *.NET 传奇*, Lulu.com, ISBN 978-1-387-06142-6, cilt 1, bölüm 16; Çince).

Daha fazla kişi katıldı ve proje, Avusturya'nın Leoben kentindeki AlphaSierraPapa şirketiyle yürütüldü. Ekip, programın nasıl yapıldığını Christian Holm, Mike Krüger ve Bernhard Spuida'nın yazdığı *Dissecting a C# Application: Inside SharpDevelop* (2003) kitabında anlattı.

Visual Studio .NET Şubat 2002'de çıktı. Tam sürümleri pahalıydı ve herkes akademik sürümü satın alamıyordu; bu yüzden ücretsiz bir IDE'nin yeri vardı. SharpDevelop, NAnt, NUnit ve NCover gibi dönemin diğer açık kaynaklı araçları üzerine kuruldu ve Visual Studio yayımlandıktan sonra da test güdümlü geliştirme için sevilmeye devam etti (*.NET 传奇*, cilt 1, bölüm 16).

Mike, 1.1'den 2.0'a kadarki çalışmanın çoğu tamamlandığında 2005'te projeden ayrıldı. O sıralarda geliştirmeye katılan Daniel Grunwald ([Mike Krüger, 2008][kruger]) sonradan teknik lider oldu.

## MonoDevelop, ayrı bir kol {#monodevelop-a-separate-line}

2003'ün sonlarında Pedro Abelleira, düzenleyiciyi ve tamamlama motorunu Linux'ta çalışabilmeleri için Gtk#'a taşımaya başladı. Bu, sonradan Todd Berman'ın bakımını yaptığı MonoDevelop oldu ([Miguel de Icaza, 2008][monodevelop]). İki IDE ayrı ayrı geliştirildi; Mike Krüger Nisan 2007'de MonoDevelop'a katıldı ([Mike Krüger, 2008][kruger]).

2008'den itibaren MonoDevelop, Unity ile birlikte gelen IDE de oldu. Xamarin daha sonra, MonoDevelop çekirdeğini kendi kapalı kaynaklı eklentileriyle birleştiren ve Windows ile OS X'i destekleyen, ancak Linux'u desteklemeyen Xamarin Studio'yu yayınladı (*.NET 传奇*, cilt 1, bölüm 16). Microsoft Xamarin'i satın aldıktan sonra Xamarin Studio, Visual Studio for Mac oldu ([Wikipedia][mdwiki]). Unity 2018.1'de Mac yükleyicisi MonoDevelop yerine Visual Studio for Mac'i içeriyordu ([Jb Evain, 2018][evain]). Visual Studio for Mac 31 Ağustos 2024'te emekliye ayrıldı (aynı sayfanın en üstündeki not).

Microsoft'un GitHub'daki MonoDevelop deposunda geliştirme 29 Ocak 2020 commit'iyle sona erdi ([Lex Li, 2020][mdend]). 2021'de yalnızca birkaç bakım commit'i geldi ve depo arşivlendi. Topluluk projesi [dotdevelop][dotdevelop], MonoDevelop'u bu son geliştirme commit'inden itibaren bir GTK kullanıcı arabirimiyle sürdürüyor. 2023 yol haritası GTK 2'den GTK 3'e geçişi planlıyordu; bu sorun kaydı Aralık 2026'da hâlâ açıktı ([dotdevelop #109][gtk3]).

Yani bugün iki ayrı kol vardır: dotdevelop MonoDevelop'u, [OpenDevelop](opendevelop.md) ise SharpDevelop'u sürdürür. Erken geçmişleri ortaktır, ancak her biri uzun yıllardır kendi başına gelişmiştir.

## Yayınlar {#releases}

git geçmişi, kodun Subversion'da olduğu Ocak 2005'te başlar.

| Sürüm | Tarih | Başlıca değişiklikler |
|---|---|---|
| 2.0 | Temmuz 2006 | Kod kapsamı, Boo desteği, ASP.NET şablonları |
| 2.1 | Mart 2007 | Birkaç çerçeveyi hedefleme, FxCop, WiX, kaynak araç seti |
| 2.2 | Haziran 2007 | Daha iyi şablonlar, SharpDevelop Reports 2.2 |
| 3.0 | Şubat 2009 | C# 3.0 tamamlama, F# ve IronPython, yeniden yazılmış bir hata ayıklayıcı, paralel derlemeler |
| 3.1 | Eylül 2009 | Bir profil oluşturucu; IronPython için Windows Forms tasarımcısı |
| 3.2 | Mayıs 2010 | IronRuby desteği |
| 4.0 | Ocak 2011 | İkisi de WPF ile yeni bir çalışma alanı ve metin düzenleyicisi; .NET 4.0 desteği; bir Git eklentisi |
| 4.1 | Eylül 2011 | NuGet, T4 şablonları, hata ayıklayıcı görselleştiricileri |
| 4.2 | Mayıs 2012 | .NET 4.5 desteği, ASP.NET MVC 3, kod kalitesi analizi |
| 4.3 | Mart 2013 | Taşınabilir kitaplıklar, Entity Framework geçişleri |
| 4.4 | Aralık 2013 | .NET 4.5.1 desteği |
| 5.0 | Ekim 2014 | NRefactory 5'e dayalı yeni bir C# motoru; yalnızca C# |
| 5.1 | Nisan 2016 | TypeScript desteği, WPF tasarımcısı iyileştirmeleri |

[Değişiklik günlüğü][changes] her yayını listeler.

git geçmişindeki yıllık commit sayıları projenin ne kadar etkin olduğunu gösterir:

| 2005 | 2006 | 2007 | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 947 | 1250 | 509 | 945 | 1530 | 1897 | 2046 | 2608 | 1777 | 1304 | 224 | 25 |

## Ondan neler çıktı {#what-came-out-of-it}

SharpDevelop'un birkaç bölümü onun çok ötesinde kullanılıyor:

- SharpDevelop ekibinin yazdığı WPF metin düzenleyicisi **AvalonEdit** ([depo][avalonedit]), Kasım 2008'de SharpDevelop'a eklendi.
- .NET kaynak koda dönüştürücüsü **ILSpy**, .NET Reflector'ın artık ücretsiz olmayacağının duyurulmasından kısa süre sonra, Şubat 2011'de ekip tarafından başlatıldı ([Jeroen Wiert Pluimers, 2011][reflector]). Kaynak koda dönüştürme motoru Nisan 2011'de SharpDevelop'a girdi. Visual Studio 2017 15.6, kaynağı olmayan bir tanıma gittiğinizde kaynak koda dönüştürülmüş kaynağı göstermek için ILSpy'ı kullandı ([sürüm notları][vs156]). 12 Ağustos 2026'da ILSpy 11.0, WPF kullanıcı arabirimini Linux ve macOS'ta da çalışan Avalonia tabanlı bir arabirimle değiştirdi ([sürüm notları][ilspy11]).
- **NRefactory**, SharpDevelop'ta ve MonoDevelop'ta C# kodunu çözümledi; iki projenin geliştiricileri de onun üzerinde çalıştı (*.NET 传奇*, cilt 1, bölüm 16).

Çalışma alanındaki her şeyi ekip yapmadı. WPF çalışma alanının yerleştirme kitaplığı **AvalonDock**'u Adolfo Marinucci oluşturdu ve SharpDevelop onun bir kopyasını onun lisansı altında tuttu ([lisans][avalondock-license]).

## Lisans {#the-license}

SharpDevelop önce GPL altındaydı. 18 Aralık 2005'te LGPL'ye ([4b887e05f8](https://github.com/icsharpcode/SharpDevelop/commit/4b887e05f8)), 25 Ocak 2014'te de MIT Lisansı'na ([6d13efe414](https://github.com/icsharpcode/SharpDevelop/commit/6d13efe414)) geçti. OpenDevelop da MIT Lisansı altındadır.

## Geliştirmenin sona ermesi {#the-end-of-development}

Nisan 2016'daki 5.1 sürümü son yayındı. Eylül 2017'de Daniel Grunwald, projenin artık geliştirilmediğini [doğruladı][end]. C# 7 ve .NET Core desteği en az iki kişi-yıl gerektirirdi; bu, hobi projesi için fazlaydı. Kaynak Ekim 2019'da `v5.1-archival` olarak etiketlendi ve [depo][repo] 16 Ekim 2020'de arşivlendi.

MIT Lisansı herkesin kodu değiştirip yayımlamasına izin verir, ancak onun bakımını yapmaya zamanı olan insanları getirmez. ILSpy ve AvalonEdit gibi kendi kullanıcıları ve bakımcıları olan bölümler devam etti; IDE bir bütün olarak durdu.

## Ekip {#the-team}

Son sürümün README dosyası şunları sayar:

- Mike Krüger, kurucu
- Daniel Grunwald, teknik lider
- Matt Ward
- Siegfried Pammer
- David Srbecky, hata ayıklayıcı
- Peter Forstmeier, SharpDevelop Reports
- Andreas Weizel
- Christoph Wille, proje yönetimi
- Bernhard Spuida

Daha pek çok kişi katkıda bulundu; tam kayıt [depodadır][repo]. OpenDevelop onların geçmişini git'te tutar ve lisansı "Copyright © 2002–2016 AlphaSierraPapa for the SharpDevelop team" bildirimini korur ([OpenDevelop](https://github.com/lextudio/OpenDevelop)).

[anniversary]: https://web.archive.org/web/2011/http://community.sharpdevelop.net/blogs/christophwille/archive/2010/09/11/happy-anniversary-10-years-of-sharpdevelop.aspx
[changes]: https://github.com/icsharpcode/SharpDevelop/wiki/Release-History
[kruger]: https://mkruegermono.blogspot.com/2008/03/background-story.html
[monodevelop]: https://tirania.org/blog/archive/2008/Mar-14.html
[mdwiki]: https://en.wikipedia.org/wiki/MonoDevelop
[evain]: https://devblogs.microsoft.com/visualstudio/visual-studio-and-unity-2018-1-even-better-together/
[mdend]: https://docs.lextudio.com/blog/the-end-of-monodevelop-80b383dab34b
[dotdevelop]: https://github.com/dotdevelop/dotdevelop
[gtk3]: https://github.com/dotdevelop/dotdevelop/issues/109
[avalonedit]: https://github.com/icsharpcode/AvalonEdit
[reflector]: https://wiert.me/2011/02/06/the-reflector-licensing-debacle/
[vs156]: https://learn.microsoft.com/en-us/visualstudio/releases/2017/vs2017-relnotes-v15.6
[ilspy11]: https://github.com/icsharpcode/ILSpy/releases/tag/v11.0
[avalondock-license]: https://github.com/icsharpcode/SharpDevelop/blob/master/src/Libraries/AvalonDock/License.rtf
[end]: https://github.com/icsharpcode/SharpDevelop/issues/799
[repo]: https://github.com/icsharpcode/SharpDevelop
