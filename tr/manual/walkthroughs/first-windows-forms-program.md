<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# İlk Windows Forms programınız

Bir pencere tasarlayın, bir düğmeye iş yaptırın ve hatalarını ayıklayın.

Bu, IDE’deki **İlk Windows Forms programınız** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir Windows Forms projesi oluşturun {#create}

Bir Windows Forms uygulaması seçin, bir ad girin ve çözümü oluşturun. "OpenAvalon Windows Forms App" Windows, macOS ve Linux'ta çalışır.

IDE’deki düğme: **Yeni çözüm**

## 2. Pencereyi tasarlayın {#design}

Form1.cs dosyasını açın. "Araç Kutusu" panelinden forma bir Button sürükleyin ve "Özellikler" panelinde Text değerini değiştirin.

## 3. Düğmeye iş yaptırın {#code}

Tasarımcıda düğmeye çift tıklayın. Düzenleyici, düğmenin Click işleyicisini açar. İçine bu satırı yazın:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

F5 tuşuna basın ve açılan pencerede düğmenize tıklayın.

IDE’deki düğme: **Hata ayıklamayı başlat**

## 4. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için MessageBox.Show satırının solundaki kenar boşluğuna tıklayın. F5 tuşuna basın ve düğmeye yeniden tıklayın: program bu satırda durur. F5 devam eder, F10 sonraki satıra geçer.

## Daha fazla bilgi {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
