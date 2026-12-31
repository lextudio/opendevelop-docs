# Gizlilik

Bu sayfa, LeXtudio Inc. tarafından işletilen [opendevelop.net](https://opendevelop.net) web sitesiyle ilgilidir. Yüklediğiniz OpenDevelop programıyla ilgili değildir. Son değişiklik: 26 Aralık 2026.

## Google Analytics, yalnızca kabul ederseniz {#google-analytics-only-if-you-accept}

İyileştirebilmek için hangi sayfaların okunduğunu bilmek istiyoruz. Site bunun için Google Tag Manager aracılığıyla Google Analytics kullanır, ancak yalnızca **Accept** seçeneğini seçtikten sonra. Ondan önce ve **Reject** seçerseniz tarayıcınız bu site için Google'a bağlanmaz ve site çerez ayarlamaz.

Kabul ederseniz:

- Google; açtığınız sayfaları, ne kadar aşağı kaydırdığınızı ve seçtiğiniz bağlantıları ve indirmeleri, tarayıcınızın ve cihazınızın türü, yaklaşık konumunuz ve IP adresinizle birlikte alır.
- Tarayıcınız `_ga` ve `_ga_4NTTFFSEWG` çerezlerini iki yıla kadar saklar. Aynı tarayıcının ziyaretlerini bir araya getirirler.
- Google verileri Amerika Birleşik Devletleri'nde ve diğer ülkelerde işleyebilir. [Google'ın bu verileri nasıl kullandığına](https://policies.google.com/technologies/partner-sites) bakın.

İstatistikleri görürüz, adınızı değil.

## Seçiminizi değiştirin {#change-your-choice}

Seçiminizi istediğiniz zaman değiştirebilirsiniz: <CookieSettings />. Kabul ettikten sonra **Reject** seçerseniz site Google Analytics'i durdurur ve çerezlerini siler.

Tarayıcınız seçimi yerel depolamasında hatırlar. Bize gönderilmez. Tarayıcınızda bu sitenin verilerini silerseniz site yeniden sorar.

## Cloudflare {#cloudflare}

Bu siteyi Cloudflare sunar. Her web sunucusu gibi IP adresinizi ve istediğiniz sayfanın adresini alır. [Cloudflare'in gizlilik politikasına](https://www.cloudflare.com/privacypolicy/) bakın.

## Tarayıcıda OpenDevelop {#opendevelop-in-the-browser}

Web sürümü tarayıcınızda [ide.opendevelop.net](https://ide.opendevelop.net/) adresinde çalışır. IDE tarayıcınızda çalışır ve kodunuzu bize göndermez. Yalnızca GitHub ile Git kullandığınızda klonladıklarınız ve gönderdikleriniz sunucumuzdan geçer. Bu bölüm yalnızca o adresle ilgilidir. Web sürümünü [başka birinin sunucusunda](manual/web-server.md) kullanıyorsanız onu işletenlere sorun.

- Dosyalarınız, ayarlarınız ve geri yüklediğiniz paketler bu tarayıcıda, o adres için tuttuğu depolamada kalır. Bilgisayarınızdan bir klasör açarsanız OpenDevelop, tarayıcı size sorduktan sonra içindeki dosyaları okur ve değiştirir.
- Bir belgede kaydetmediğiniz değişiklikler varken tarayıcı, metninin bir kopyasını, açık çözüm ve dosya adları ile imlecin yeriyle birlikte aynı depolamada tutar. Belgeyi kaydettiğinizde veya kapattığınızda kopya gider. Bir çökmeden sonra geri getirilemeyen metin, siz silene kadar kalır.
- Cloudflare, bu siteyi olduğu gibi sayfayı da sunar.
- Klonladığınızda, çektiğinizde veya gönderdiğinizde tarayıcınız Git'in isteklerini ide.opendevelop.net adresine gönderir ve Cloudflare'de çalışan oradaki küçük bir program onları GitHub'a iletir. GitHub diğer sitelerin sayfalarına doğrudan yanıt vermez. Depoların adları, içerikleri ve oturum açmanız bu programdan geçer. Programın kendisinde onları saklayan veya günlüğe yazan bir kod yoktur. Yine de Cloudflare'de çalışır ve Cloudflare, IP adresiniz ve depoların adlarıyla birlikte isteklerin günlüklerini tutabilir: [Cloudflare'in gizlilik politikasına](https://www.cloudflare.com/privacypolicy/) bakın. [Kodunu](https://github.com/lextudio/opendevelop-web/blob/master/server.js) okuyabilirsiniz.
- GitHub'ın kendi sayfasında, **OpenDevelop Web** GitHub App'i ile oturum açarsınız; bu yüzden parolanızı hiç almayız. GitHub sayfaya en fazla sekiz saatlik bir anahtar verir. Yalnızca sayfanın belleğindedir ve sayfayı kapattığınızda veya yeniden yüklediğinizde kaybolur. GitHub ayarlarınızdan izni istediğiniz zaman geri alabilirsiniz. [GitHub'ın gizlilik bildirimine](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement) bakın.
- Oturum açtıktan sonra tarayıcınız adınızı, resminizi ve depolarınızın listesini doğrudan GitHub'dan alır.
- Git olmadan oturum açmanız gerekmez ve bunların hiçbiri olmaz.
- Paketleri geri yüklediğinizde veya aradığınızda tarayıcınız nuget.org'a ve eklediğiniz diğer paket kaynaklarına bağlanır. Bunlar IP adresinizi ve paketlerin adlarını alır. nuget.org için [Microsoft'un gizlilik bildirimine](https://go.microsoft.com/fwlink/?LinkId=521839) bakın.
- Çalıştırdığınız bir program başka sunuculara kendisi bağlanabilir.
- Web sürümünde Google Analytics yoktur. opendevelop.net'te kabul ettiyseniz tarayıcınız iki çerezini ide.opendevelop.net adresine de gönderir; orada onları kullanmayız.

Her şeyi silmek için tarayıcınızda ide.opendevelop.net verilerini silin. Bilgisayarınızın klasörlerindeki dosyalar kalır.

## Sorular {#questions}

[lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues) deposunda bir issue açın. Issue'lar herkese açıktır; bu yüzden içlerine kişisel veri yazmayın.
