# .resx dosyalarını çevirme

Çevirmen bir uygulamanın çevirilerini düzenler. Özgün metinleri içeren `Text.resx` dosyasının yanındaki `Text.fr.resx` gibi bir kültür dosyasını açar. Dosyanın **Çevirmen** sekmesini seçin. gettext `.po` dosyalarını da düzenler.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir programı çevirin](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Ne gösterir {#what-it-shows}

Her satır; özgün metni, çevirinizi ve bir durumu olan bir metindir. Çevirisi olmayan metin **Çevrilmemiş**'tir.

Çevirmen çevirileri de denetler: kaybolan bir `{0}` gibi bozuk yer tutucuları, sözlükteki sözcükleri ve birbirinden farklı çevirileri. Bir inceleme durumu tutar, önizlemeden sonra metni değiştirir, başvuru için özgün metnin yanında başka bir dil gösterir ve [Sohbet](chat.md) içinde seçtiğiniz ajanla eksik girdileri çevirebilir. Çeviri, metinleri o ajanın hizmetine gönderir. Makine çevirilerini yayınlamadan önce okuyun.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta, 6.0.0'ın bir test sürümüyle, IDE'nin otomasyonu aracılığıyla: iki metninden biri çevrilmiş bir Fransızca dosya böyle sayıldı, kaybolan `{0}` bildirildi ve Çevirmen eksik metnin çevirisini planladı. Çeviriyi çalıştırmadım. Sözlük, inceleme, değiştirme ve başvuru işlevleri denenmedi; Windows ve Linux da denenmedi.
