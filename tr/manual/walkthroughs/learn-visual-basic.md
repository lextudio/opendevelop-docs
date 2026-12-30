<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Visual Basic öğrenin

Küçük bir program yazın, onu çalışırken izleyin ve bir sonrakine pencere ekleyin.

Bu, IDE’deki **Visual Basic öğrenin** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir konsol programı oluşturun {#create}

"Konsol Uygulaması" (Console App) seçeneğini belirleyin, dili VB olarak ayarlayın, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. İlk satırlarınızı yazın {#write}

"Projeler" panelinden Program.vb dosyasını açın ve metnini bu satırlarla değiştirin:

```vb
Module Program
    Sub Main()
        Console.Write("Your name: ")
        Dim name = Console.ReadLine()
        Console.WriteLine($"Hello, {name}!")
    End Sub
End Module
```

## 3. Programı çalıştırın {#run}

F5 tuşuna basın. Program "Terminal" panelinde adınızı sorar. Oraya tıklayın, adınızı yazın ve Enter tuşuna basın.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. Bir şeyi tekrarlayın {#loop}

End Sub üstüne bir döngü ekleyin ve F5 tuşuna yeniden basın:

```vb
        For i = 1 To 3
            Console.WriteLine($"{i}: {name}")
        Next
```

3 sayısını başka bir sayıyla değiştirin ve ne olduğunu görün. Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Programı çalışırken izleyin {#breakpoint}

Kesme noktası koymak için döngüdeki satırın solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program orada durur. Değerini görmek için i veya name üzerine gelin, devam etmek için F5 tuşuna basın.

## 6. Penceresi olan bir program oluşturun {#window}

Programı Shift+F5 ile durdurun. Sonra başka bir çözüm oluşturun: "OpenAvalon Windows Forms App" seçeneğini ve VB dilini belirleyin. Program Windows, macOS ve Linux'ta çalışır.

IDE’deki düğme: **Yeni çözüm**

## 7. Bir düğmeye iş yaptırın {#button}

Form1.vb dosyasını açın ve "Araç Kutusu" panelinden forma bir Button sürükleyin. Düğmeye çift tıklayın: düzenleyici, tıklamayı işleyen yöntemi açar. Bu satırı End Sub üstüne yazın, F5 tuşuna basın ve düğmenize tıklayın:

```vb
        MessageBox.Show("Hello!")
```

## 8. Öğrenmeye devam edin {#more}

El kitabı, WPF ve Windows Forms ile Visual Basic hakkında daha fazla bilgi verir.

[El kitabını aç](../../../manual/vb-fsharp-desktop.md)

## Daha fazla bilgi {#read-more}

- [İlk projeniz](../first-project.md)
