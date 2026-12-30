<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# İleri düzey hata ayıklama

Koşullar, günlük noktaları, özel durumlar, iş parçacıkları, Hot Reload ve daha fazlası.

Bu, IDE’deki **İleri düzey hata ayıklama** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program hazırlayın {#prepare}

Bir C# konsol programı oluşturun ve Program.cs dosyasının metnini şu satırlarla değiştirin:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Yalnızca gerektiğinde durun {#condition}

Kesme noktası koymak için total += Square(i) bulunan satırın solundaki kenar boşluğuna tıklayın, sonra kesme noktasına sağ tıklayın. "Koşullu" seçeneğini belirleyin, i == 50 girin ve F5 tuşuna basın. Program yalnızca 50. turda durur.

## 3. Değerleri inceleyin ve değiştirin {#inspect}

İmleci total üzerine getirip Shift+F9 tuşlarına basın. "Hızlı İzleme" değerini gösterir ve total / i gibi ifadeleri de hesaplar. "Yerel Değişkenler" panelinde (Görünüm > Hata Ayıklama > Yerel Değişkenler) i için başka bir değer verebilirsiniz; program onunla devam eder.

## 4. İstediğiniz yere adımlayın {#step}

F11 Square içine girer, Shift+F11 geri çıkar, F10 çağrının üzerinden geçer. Bir satıra sağ tıklayıp hemen oraya gitmek için "İmlece Kadar Çalıştır", aradaki satırları çalıştırmadan oradan devam etmek için "Geçerli Deyimi Ayarla" seçeneğini belirleyin.

## 5. Durmak yerine çıktıya yazın {#log}

Kesme noktasına sağ tıklayın, koşulu silin, "Günlük" seçeneğini belirleyin ve şu metni girin:

```text
{i}: {total}
```

F5 tuşuna basın. Program durmaz ve "Çıktı" paneli her turun değerlerini gösterir.

## 6. Özel durumlarda durun {#exceptions}

Hata ayıklayıcı, hiçbir yerde yakalanmayan bir özel durumda durur ve türünü ve iletisini gösteren bir kart açar. Yakalananlarda da durmak için "Araçlar > Seçenekler > Hata Ayıklama" altında "Yakalanan özel durumlarda duraklat" seçeneğini açın. Hangileri olacağını "Özel durumları seçin" belirler.

## 7. İş parçacıklarına ve görevlere bakın {#threads}

Program duraklatılmışken "Görünüm > Hata Ayıklama" altında bunun için paneller vardır: "Paralel Yığınlar" tüm iş parçacıklarının çağrılarını tek bir resimde çizer, "Görevler" bitmemiş zaman uyumsuz işleri listeler, "İş Parçacıkları" ise bir iş parçacığına geçmenizi veya onu dondurmanızı sağlar.

## 8. Çalışırken kodu değiştirin {#hot-reload}

Programı durdurun ve Square üzerindeki satırları şunlarla değiştirin:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

F5 tuşuna basın. Sonra n \* n ifadesini n + n yapın ve "Hata Ayıkla > Hot Reload Değişikliklerini Uygula" komutunu seçin. Çalışan program yeni sonucu yazdırır.

## 9. Zaten çalışan bir programda hata ayıklayın {#attach}

"Hata Ayıkla > İşleme Ekle" çalışan bir .NET programına bağlanır, "Ayır" ise onun çalışmaya devam etmesini sağlar. "Hata Ayıkla > Dökümü Farklı Kaydet" duraklatılmış programın durumunu bir dosyada saklar; bu dosyayı sonra "Bellek Dökümünde Hata Ayıkla" açar.

## 10. Devam edin {#more}

El kitabı, hata ayıklayıcının tüm pencerelerini ve komutlarını açıklar.

[El kitabını aç](../debugging.md)
