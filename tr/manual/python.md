# Python

Python eklentisi, Python dosyaları ve projeleri için tamamlama, denetimler, çalıştırma, hata ayıklama ve testler ekler.

> **Yeni ve önizleme.** Eklenti, [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) deposunun `v6.0.2` yayınının bir parçasıdır ve OpenDevelop 6.0.0 ve sonrasıyla çalışır. [Ek eklentiler](extra-addins.md) sayfasında anlatıldığı gibi **Eklenti Yöneticisi**'nden yükleyin.

## Gerekenler {#what-you-need}

Eklenti Python'u veya araçlarını içermez. Bunları kendiniz yükleyin:

- **Python.**
- **ty**, tamamlama, tür denetimleri ve gezinme için: `uv tool install ty`. Onsuz bir Python dosyası renklendirilir ve **Hata Listesi** ty gerektiğini söyler.
- **Ruff**, lint düzeltmeleri ve biçimlendirme için. Onsuz ty tek başına çalışır ve Ruff'ın eksik olduğunu söyleyen bir şey yoktur.
- **debugpy**, hata ayıklama için; programınızı çalıştıran Python'a yüklenir: `python -m pip install debugpy`.
- **pytest**, testler için.

OpenDevelop, dosyanızın yanındaki veya üstündeki sanal ortamı (`.venv` veya `venv`), yoksa `PATH` üzerindeki `python3`'ü kullanır. Başka birini **Araçlar > Seçenekler > Python** içinde seçin.

## Dosya çalıştırma ve hata ayıklama {#run-and-debug-a-file}

Bir `.py` dosyası açın ve terminalde çalıştırmak için **Hata Ayıklama > Run Python File** veya kesme noktaları, adımlama, **Çağrı Yığını**, **Yerel Değişkenler** ve **İzleme** ile hata ayıklamak için **Hata Ayıklama > Debug Python File** seçin. İkisi de düzenleyicinin sağ tıklama menüsünde de bulunur.

**Hata Ayıklama > Attach to debugpy...**, `python -m debugpy --listen 5678 app.py` ile başlattığınız bir programa bağlanır.

**Araçlar > Seçenekler > Python** sayfasında yorumlayıcı, programınızın bağımsız değişkenleri, **Just My Code**, çıktının nereye gideceği ve bir projenin paketlerinin proje açıldığında yüklenip yüklenmeyeceği bulunur.

## Projeler {#projects}

Yeni Proje penceresinde bir **Python Application** şablonu vardır. `main.py` içeren bir `.pyproj` projesi oluşturur. **F5** hata ayıklar, **Ctrl+F5** çalıştırır. **Proje** menüsünde **Create Python Environment** bir sanal ortam oluşturur, **Select Python Interpreter** ise projenin yorumlayıcısını seçer.

## Testler {#tests}

**Birim Testleri** paneli, Python projelerinin ve bir pytest veya Python proje dosyası bulunan klasörlerin pytest testlerini listeler. Bkz. [Birim testi](unit-testing.md).

## Neler denendi {#what-was-tried}

Geliştiriciler eklentiyi Ubuntu'da (ARM64) OpenDevelop 6.0.2'ye Eklenti Yöneticisi ile yükledi. Bir `.py` dosyası renkli açıldı ve ty olmadan **Hata Listesi** onu istedi. Bu yayında tamamlama, hata ayıklama, testler ve `.pyproj` şablonu denenmedi. Bu eklentiyi ben denemedim.
