# Dockerfile vurgulama ve kod tamamlama

Bu, [ek eklentilerden](extra-addins.md) biri olan Container Manager eklentisinin parçasıdır ve OpenDevelop 6.0.0 veya daha yenisini gerektirir.

OpenDevelop, Dockerfile dosyalarını yalnızca eklentiyle renklendirir. Tamamlama, üzerine gelme bilgisi, sorunlar, biçimlendirme ve ana hat, OpenDevelop'un yüklemediği bir dil sunucusu gerektirir. Docker gerekmez.

## Hangi dosyalar {#which-files}

Eklenti, büyük/küçük harf fark etmeksizin şu adları alır:

- `Dockerfile` ve `Dockerfile.*`
- `Containerfile` ve `Containerfile.*`
- `*.dockerfile` ve `*.containerfile`

Uzantısı başka bir dile ait olan dosya o dilde kalır. `Dockerfile.cs` bir C# dosyasıdır.

## Dil sunucusunun sağladıkları {#what-the-language-server-gives-you}

Dil sunucusuyla bir Dockerfile şunlara sahiptir:

- **Hata Listesi**'nde ve dalgalı alt çizgi olarak sorunlar. Metin düzeltilince kaybolurlar.
- İstek üzerine ve yazarken tamamlama.
- Üzerine gelme bilgisi.
- Tanıma Git. `COPY --from=build` üzerinde `build` adlı aşamaya gider.
- Devam satırlarını girintileyen biçimlendirme.
- Anlamsal renklendirme.
- **Ana Hat** paneli.
- Yeniden adlandırma. İmleci bir aşama adına getirip Ctrl+R tuşlarına basın veya **Arama** menüsünü kullanın. Bildirim ile `COPY --from=...` gibi kullanımları birlikte değişir. Yeni ad `-` veya `.` içerebilir, yalnızca eski ad içeriyorsa.
- Hızlı düzeltmeler. İmleçteki ampul sunucunun düzeltmelerini sunar, örneğin `from` sözcüğünü büyük harfe çevirmek.

Bu sunucu sunmadığı için Başvuruları Bul kullanılamaz.

## Dil sunucusunu yükleme {#install-the-language-server}

İki şey gerekir:

1. [Node.js](https://nodejs.org).
2. Komutu `docker-langserver` olan `dockerfile-language-server-nodejs` npm paketi. Bu, MIT lisanslı [dockerfile-language-server](https://github.com/rcjsuen/dockerfile-language-server) projesidir.

Node.js'i yükleyin, ardından çalıştırın:

```bash
npm install --global dockerfile-language-server-nodejs
```

Bundan sonra herhangi bir Dockerfile'ı yeniden açın. OpenDevelop'u yeniden başlatmanız gerekmez.

## OpenDevelop nereye bakar {#where-opendevelop-looks}

OpenDevelop sunucuyu şu sırayla arar ve bulunduğu ilk yerde durur:

1. Sunucunun tam yolunu tutan `OD_DOCKERFILE_LSP_BIN` ortam değişkeni. Ayarlandığında başka hiçbir yer aranmaz.
2. `PATH`.
3. macOS ve Linux'ta: `/opt/homebrew/bin`, `/usr/local/bin`, `~/.npm-global/bin` ve `nvm` sürümleri. Windows'ta: `%APPDATA%\npm` ve `Program Files\nodejs`.

OpenDevelop sunucuyu yanında bulduğu `node` ile çalıştırır. Böylece `nvm` çalışır ve OpenDevelop'u bir terminalden başlatmanız gerekmez.

## Bulunamazsa {#if-it-is-not-found}

Bu durumda bir Dockerfile açmak **Hata Listesi**'ne hata değil bir ileti ekler. Kaynağı **Container Manager**'dır ve Node.js'in mi yoksa npm paketinin mi eksik olduğunu söyler. Renklendirme yine çalışır.

Bu sayfaya gelmek için iletinin bağlam menüsünden **Yardım Bağlantısını Aç** komutunu seçin. Yukarıdaki gibi eksik olanı yükleyin ve bir Dockerfile'ı yeniden açın.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta, `PATH` içinde bulunan `dockerfile-language-server-nodejs` 0.15.0 ile IDE'de: sorunlar, tamamlama, üzerine gelme bilgisi, Tanıma Git, biçimlendirme, anlamsal renklendirme ve **Ana Hat** paneli `Dockerfile.dev` adlı bir dosyada da çalıştı. Ampul düzenleyicide bir düzeltme uyguladı. Bir aşama bildiriminde ve kullanımında yeniden adlandırıldı. O yeniden adlandırma dil hizmeti üzerinden gitti; yeniden adlandırma iletişim kutusunun kendisi denenmedi. Eksik sunucu iletisi, bağlantısı ve yeniden başlatmadan sunucunun bulunması sahte bir sunucuyla denendi.

Linux'ta yalnızca sunucu arama testleri bir kapsayıcıda geçti. IDE orada denenmedi. Windows'ta geliştiriciler renkleri gördü, ancak kimse dil sunucusunu denemedi.
