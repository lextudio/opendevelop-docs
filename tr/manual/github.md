# GitHub

OpenDevelop GitHub'daki depolarınızı gösterebilir, birini klonlayıp açabilir. Bu sayfa masaüstü sürümüyle ilgilidir. [Web sürümü](web.md#git) farklı biçimde oturum açar.

OpenDevelop'u kullanmak için GitHub hesabı gerekmez ve asla kendiliğinden oturum açmanızı istemez.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [GitHub ile çalışın](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## Oturum açmanın kattıkları {#what-a-sign-in-adds}

| Yapılacak iş | Oturum açmadan | Oturum açılmışken |
|---|---|---|
| Proje oluşturma, düzenleme, derleme ve hata ayıklama | Evet | Evet |
| Herkese açık depoları klonlama | Evet | Evet |
| Depolarınızı görme ve arama | Hayır | Evet |
| Özel depoları klonlama | Git oturum açabiliyorsa | Evet |
| Değişiklikleri GitHub'a gönderme | Git oturum açabiliyorsa | Git oturum açabiliyorsa |

Oturum açma liste ve klonlama içindir. Sonradan çektiğinizde veya gönderdiğinizde `git`, terminalde olduğu gibi kendi oturum bilgilerini kullanır.

## Depoyu klonlayıp açma {#clone-and-open-a-repository}

Bilgisayarınızda `git` gerekir.

1. **Dosya > GitHub Deposu Aç** komutunu veya Başlangıç Sayfası'ndaki düğmeyi seçin.
2. Depolarınızdan birini seçin. **Depolarda ara** ve sahipler listesi listeyi kısaltır. Başka bir depo için **Depo** kutusuna `owner/name` veya github.com'daki adresini girin.
3. İsterseniz başka bir **Branch** veya **Klasör** seçin.
4. **Klonla**'yı seçin.

**İptal** çalışan bir klonlamayı durdurur ve yeni klasörünü kaldırır.

OpenDevelop alt modülleri de alır. Ardından çözümü, yoksa bir projeyi veya `README.md` dosyasını açar. Depo zaten klasördeyse düğme **Aç**'tır.

OpenDevelop için yeni bir klasör önce [güveninizi](workspace-trust.md) isteyebilir.

## Oturum açma {#sign-in}

1. Menü satırının sağ ucunda **Oturum aç**'ı seçin. Bir tablo oturum açmanın neler kattığını gösterir.
2. Orada **Oturum aç**'ı seçin. OpenDevelop bir kod gösterir.
3. **Kodu kopyala ve GitHub'ı aç**'ı seçin. Tarayıcınız açılır.
4. Kodu GitHub'da girin ve **OpenDevelop Desktop** uygulamasına izin verin. Yalnızca depolarınızı okuyabilir. Web sürümü başka bir uygulama kullanır.

Ardından resminiz ve adınız **Oturum aç**'ın yerini alır. Yalnızca OpenDevelop'un size gösterdiği bir kodu girin, birinin gönderdiği kodu asla girmeyin.

OpenDevelop parolanızı asla almaz. Oturum bilgisini sisteminizin gizli bilgiler deposunda tutar; böylece yeniden başlatmadan sonra oturumunuz açık kalır:

| Sistem | Depo |
|---|---|
| Windows | Credential Manager |
| macOS | Keychain |
| Linux | `secret-tool` programı aracılığıyla masaüstünüzün anahtarlığı. Bu program yoksa oturum OpenDevelop ile sona erer |

## Özel bir depo eksikse {#if-a-private-repository-is-missing}

OpenDevelop yalnızca uygulamaya erişim verdiğiniz özel depoları görür:

1. Menü satırında adınıza tıklayın ve **Depo erişimini yönet**'i seçin.
2. GitHub'da hesabı veya kuruluşu, ardından depoları seçin. Bir kuruluşun bunu onaylaması gerekebilir.
3. **GitHub Deposu Aç**'a dönün ve **Yenile**'yi seçin.

## Oturumu kapatma {#sign-out}

Adınıza tıklayın ve **Oturumu kapat**'ı seçin. Bu, oturum bilgisini bilgisayarınızdan siler. İzni de geri almak için [GitHub ayarlarınızda](https://github.com/settings/apps/authorizations) **OpenDevelop Desktop**'ı kaldırın.

Bu sayfa kaynak koddan yazıldı. Masaüstü sürümünde henüz kimse gerçek bir hesapla oturum açmadı; diğer adımları ben de denemedim.
