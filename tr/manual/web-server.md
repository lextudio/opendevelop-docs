---
description: OpenDevelop'un web sürümünü kendi adresinizden sunun. Cloudflare'e nasıl dağıtılır, başka bir sunucunun ne göndermesi gerekir ve nasıl güncellenir.
---

# Web sürümünü kendi sunucunuza koyun

[ide.opendevelop.net](web.md), biz bir sürüm yayınladığımızda yeni sürüm alır. Ne zaman değişeceğine kendiniz karar vermek için web sürümünü kendi adresinizden sunun. [lextudio/opendevelop-web](https://github.com/lextudio/opendevelop-web) deposundaki, hazır dosyalardan oluşan bir klasördür. IDE ziyaretçinin tarayıcısında çalışır; bu yüzden sunucunun .NET'e veya veritabanına gereksinimi yoktur. Yalnızca [Git](web.md#git) sunucuda küçük bir program gerektirir ve bu Cloudflare için hazırdır.

## Önce adresi seçin {#choose-the-address-first}

- Dosyalar kökünde olacak biçimde `ide.example.com` gibi kendine ait bir ana bilgisayar adı alın. Kullanıcılarınızın çalıştırdığı programlar IDE ile aynı adrese sahiptir; bu yüzden oraya başka bir site koymayın.
- Başkaları kullanmadan önce kalıcı adı seçin. Tarayıcılar kullanıcılarınızın projelerini ve ayarlarını tek bir adres için saklar; bu yüzden başka bir adrese taşınmazlar.
- Tarayıcıların güvendiği bir sertifikayla HTTPS gerektirir. Yalnızca kendi bilgisayarınızda deneme için `http://localhost` onsuz çalışır.

## Cloudflare'e dağıtma {#deploy-to-cloudflare}

1. Depoyu çatallayın (fork).
2. `wrangler.jsonc` içinde `routes` değerini adresinizle değiştirin veya Cloudflare'in verdiği adresi kullanmak için çıkarın.
3. Cloudflare panosunda deponuzdan `opendevelop-web` adlı, derleme komutu olmayan ve dağıtım komutu `npx wrangler deploy` olan bir Worker oluşturun.

Ardından her gönderme `site` klasörünü dağıtır. Node.js 22 veya üstü olan bir bilgisayardan da dağıtabilirsiniz:

```bash
npm install
npx wrangler login
npm run deploy
```

Rocket Loader ve Email Address Obfuscation gibi dosyaları yolda değiştiren şeyleri kapatın.

### Git ve GitHub'da oturum açma {#github-app}

Depodaki `server.js`, Git'in isteklerini GitHub'a iletir ve `/open/` ile başlayan adresleri yanıtlar. `wrangler.jsonc` içinde `GITHUB_APP_ID` ve `GITHUB_APP_NAME`, ide.opendevelop.net uygulamasını adlandırır; bu, sizin adresinizde çalışmaz. Birini seçin:

- **Oturum açma yok:** iki değeri çıkarın. O zaman sitenizi açabilen herkes onun üzerinden herkese açık depoları klonlayabilir. Özel depolar ve `git push` çalışmaz.
- **Kendi uygulamanız:** herkes oturum açmak zorundadır ve özel depolar ile `git push` çalışır.
  1. `https://<your address>/github/signed-in` geri çağırma adresiyle ve **Contents: Read and write** depo izniyle [bir GitHub App kaydedin](https://github.com/settings/apps/new). Herhangi bir hesabın yüklemesine izin verin, kullanıcı belirteçlerinin süre sonunu açık tutun ve webhook'u kapatın.
  2. İstemci kimliğini `GITHUB_APP_ID` değerine, herkese açık adresinin son kısmını da `GITHUB_APP_NAME` değerine koyun.
  3. Uygulama için bir istemci gizli anahtarı oluşturun ve Cloudflare panosunda Worker'a `GITHUB_APP_SECRET` gizli değeri olarak ekleyin. Onu asla deponun bir dosyasına koymayın.

## Başka bir sunucu kullanma {#use-another-server}

`site` klasörünü şu üst bilgilerle gönderen her statik dosya sunucusu çalışır. Bunlar Cloudflare'in okuduğu, diğer sunucuların çoğunun okumadığı `_headers` dosyasındadır; bu yüzden sunucunuzun yapılandırmasına girin. `server.js` dosyasını kendi yönteminizle çalıştırmadığınız sürece `/open/` ve Git orada çalışmaz.

| Hedef | Üst bilgi | Neden |
|---|---|---|
| Her dosya | `Cross-Origin-Opener-Policy: same-origin` | Sayfa, çalışanlarıyla (worker) belleği paylaşır |
| Her dosya | `Cross-Origin-Embedder-Policy: require-corp` | Aynı neden |
| `.wasm` dosyaları | `Content-Type: application/wasm` | Tarayıcı onları gelirken derler |
| `v-...` klasöründeki `parts` | `Content-Encoding: zstd` | Bu dosyalar zaten sıkıştırılmıştır. Sunucu onları yeniden sıkıştırmamalıdır |
| `index.html` | `Cache-Control: no-cache` | Tarayıcı her seferinde yeni sürüm ister |
| `v-...` klasörü | `Cache-Control: public, max-age=31536000, immutable` | Dosyaları asla değişmez. Yeni sürümün yeni bir klasörü vardır |

Eksik bir dosya, son üst bilgi olmadan 404 yanıtı almalıdır. Aksi halde tarayıcı o yanıtı saklar.

## Denetleme {#check-it}

Adresinizi Chrome veya Edge'de açın. İki `Cross-Origin` üst bilgisi eksikse sayfa bunu büyük indirme başlamadan söyler. Ardından `Menu` örneğini açın ve [Bir örnek deneyin](web.md#try-a-sample) bölümündeki gibi Ctrl+F5 tuşlarına basın. Bu, tarayıcının ancak o zaman indirdiği .NET SDK'yı da sınar.

## Güncelleme {#update}

Deponun yeni commit'lerini çatalınıza alın. Başka bir sunucuda, dosyaları henüz orada olmayan bir sayfayı kimsenin almaması için önce yeni `v-...` klasörünü, en son `index.html` dosyasını kopyalayın. Hâlâ açık olan sekmeler için eski klasörü bir süre yerinde bırakın.

## Nelerden sorumlusunuz {#what-you-are-responsible-for}

Bu sunucuyu siz işletirsiniz; bu yüzden günlükleri ve gizlilik bildirimi sizin işinizdir. Git ile kullanıcılarınızın kodu ve oturum açması onun üzerinden geçer. Bu sitenin [gizlilik sayfası](../privacy.md#opendevelop-in-the-browser) yalnızca ide.opendevelop.net ile ilgilidir. Kullanıcılarınızın tarayıcıları da paketler geri yüklenirken nuget.org'a veya ekledikleri paket kaynaklarına bağlanır.

Sitedeki her şeyin lisansları `licenses` klasöründedir. Bu klasörü yerinde bırakın.

Bu sayfa deponun README dosyasını ve dosyalarını izler. Kendim bir kopya dağıtmadım.
