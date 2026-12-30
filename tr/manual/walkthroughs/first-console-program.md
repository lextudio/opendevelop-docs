<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# İlk konsol programınız

Sayı tahmin edilen bir oyun yazın, oynayın ve içine bakın.

Bu, IDE’deki **İlk konsol programınız** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir konsol programı oluşturun {#create}

"Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Oyunu yazın {#write}

"Projeler" panelinden Program.cs dosyasını açın ve metnini bu satırlarla değiştirin:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("1 ile 10 arasında bir sayı: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Çok küçük" : guess > secret ? "Çok büyük" : "Doğru!");
}
```

## 3. Programı çalıştırın {#run}

F5 tuşuna basın. Program "Terminal" panelinde bir sayı sorar. Oraya tıklayın, bir sayı yazıp Enter tuşuna basın ve doğrusunu bulana kadar sürdürün.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için int.TryParse satırının solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program bu satırda durur. secret üzerine gelin; tahmin etmeden önce sayıyı öğrenirsiniz. F5 devam eder, F10 sonraki satıra geçer.

## Daha fazla bilgi {#read-more}

- [İlk projeniz](../first-project.md)
- [Hata ayıklama](../debugging.md)
