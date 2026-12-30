<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Birkaç projeyle çalışın

Kodu ayrı bir kitaplığa koyun ve programınızda kullanın.

Bu, IDE’deki **Birkaç projeyle çalışın** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program oluşturun {#create}

"Konsol Uygulaması" (Console App) seçeneğini belirleyin, bir ad girin ve çözümü oluşturun.

IDE’deki düğme: **Yeni çözüm**

## 2. Bir sınıf kitaplığı ekleyin {#library}

"Projeler" panelinde çözüme sağ tıklayın ve "Ekle > Yeni Proje" komutunu seçin. "Sınıf Kitaplığı" (Class Library) seçeneğini belirleyin ve Greetings adını verin. .NET sürümü, programın sürümünden daha yeni olmamalıdır.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. İçine bir sınıf yazın {#class}

Greetings projesinin Class1.cs (Class1.vb) dosyasını açın ve metnini bu satırlarla değiştirin:

C#:

```csharp
public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

Visual Basic:

```vb
Public Module Greeter
    Public Function Hello(name As String) As String
        Return $"Hello, {name}!"
    End Function
End Module
```

public, kodu diğer projeler için görünür kılar.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Bir başvuru ekleyin {#reference}

Programınızın projesine sağ tıklayın ve "Başvuru Ekle" seçeneğini belirleyin. "Projeler" sekmesinde Greetings onay kutusunu işaretleyin ve "Ekle" düğmesini seçin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 5. Kitaplığı kullanın {#use}

Program.cs (Program.vb) dosyasının metnini bu satırlarla değiştirin:

C#:

```csharp
Console.WriteLine(Greeter.Hello("OpenDevelop"));
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Console.WriteLine(Greetings.Greeter.Hello("OpenDevelop"))
    End Sub
End Module
```

Ardından bu adımı tamamlandı olarak işaretleyin.

## 6. Programı çalıştırın {#run}

F5 tuşuna basın. Program Greetings projesine başvurduğu için OpenDevelop önce onu derler, sonra programı başlatır. Başka bir projeyi başlatmak için ona sağ tıklayın ve "Başlangıç Projesi olarak Ata" seçeneğini belirleyin.

IDE’deki düğme: **Hata ayıklamayı başlat**

## Daha fazla bilgi {#read-more}

- [Several projects in one solution](../../../manual/several-projects.md)
- [Projeler ve çözümler](../projects.md)
