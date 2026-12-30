<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# C# öğrenin

Küçük bir program yazın, çalıştırın ve adım adım izleyin.

Bu, IDE’deki **C# öğrenin** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir konsol programı oluşturun {#create}

"Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. İlk satırlarınızı yazın {#write}

"Projeler" panelinden Program.cs dosyasını açın ve metnini bu satırlarla değiştirin:

```csharp
Console.Write("Your name: ");
string? name = Console.ReadLine();
Console.WriteLine($"Hello, {name}!");
```

## 3. Programı çalıştırın {#run}

F5 tuşuna basın. Program "Terminal" panelinde adınızı sorar. Oraya tıklayın, adınızı yazın ve Enter tuşuna basın.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. Bir şeyi tekrarlayın {#loop}

Sona bir döngü ekleyin ve F5 tuşuna yeniden basın:

```csharp
for (int i = 1; i <= 3; i++)
    Console.WriteLine($"{i}: {name}");
```

3 sayısını başka bir sayıyla değiştirin ve ne olduğunu görün. Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Programı çalışırken izleyin {#breakpoint}

Kesme noktası koymak için döngüdeki satırın solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program orada durur. Değerini görmek için i veya name üzerine gelin, devam etmek için F5 tuşuna basın.

## 6. Öğrenmeye devam edin {#more}

Microsoft'un C# turu dili adım adım anlatır. Örneklerini bu projede deneyebilirsiniz.

[C# turunu aç](https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/)

## Daha fazla bilgi {#read-more}

- [İlk projeniz](../first-project.md)
- [Hata ayıklama](../debugging.md)
- [OpenDevelop in the browser](../../../manual/web.md#learn-csharp)
