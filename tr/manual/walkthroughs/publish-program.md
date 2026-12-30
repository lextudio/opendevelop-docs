<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir OpenAvalon uygulaması yayımlayın

Programınızdan başkalarının yükleyebileceği bir paket yapın.

Bu, IDE’deki **Bir OpenAvalon uygulaması yayımlayın** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Programı açın veya oluşturun {#create}

OpenAvalon projenizi açın veya "Dosya > Yeni > Çözüm" komutunu, ardından "OpenAvalon WPF Application" seçeneğini belirleyin.

## 2. Çalıştığını görün {#run}

F5 tuşuna basıp programı deneyin. Sonra kapatın.

## 3. Sihirbazı başlatın {#wizard}

"Projeler" panelinde projeyi seçip bu düğmeye basın veya projeye sağ tıklayıp "Yayımla" seçeneğini belirleyin. Başkalarının ne alacağını seçin: .msix paketi Windows'ta, .app veya .dmg macOS'ta, .deb paketi Linux ve macOS'ta yapılır.

IDE’deki düğme: **Yayımla**

## 4. Uygulamayı tanımlayın {#about}

Adı, Uygulama Kimliği'ni ve sürümü girin. Kimlik tüm sürümlerde aynı kalır, örneğin com.example.myapp. Bu değerler proje dosyasına kaydedilir. Linux paketi için paket sorumlusunu da girin.

## 5. İmzaya karar verin {#sign}

İmzalı bir paket uyarı vermeden yüklenir. Bunun için Windows'ta bir sertifika, macOS'ta ise Apple'ın Developer ID'si gerekir. Sihirbazı denerken imzayı atlayabilirsiniz.

## 6. Paketi alın {#result}

Son sayfa paketi derler. "Klasörde Göster" dosyaya götürür. Sayfa, kendi betiklerinizde kullanabileceğiniz komutu da gösterir.

## 7. Başka bir bilgisayarda deneyin {#try}

Paketi .NET SDK bulunmayan bir bilgisayara yükleyin. Yeniden yayımlamadan önce sürümü yükseltin.

## Daha fazla bilgi {#read-more}

- [Publish a program](../../../manual/publishing.md)
