<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# F# öğrenin

Hemen bir satır deneyin, sonra bir birleşim, iki dosya ve bir kesme noktası içeren küçük bir program yazın.

Bu, IDE’deki **F# öğrenin** adım adım kılavuzudur. IDE’de **Yardım > Adım adım kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. F# Interactive'i açın {#interactive}

F# Interactive, kodu siz girdikçe ve proje gerekmeden çalıştırır. "Terminal" panelinde açılır.

IDE’deki düğme: **F# Interactive**

## 2. Birkaç satır deneyin {#try}

Bu satırları F# Interactive'e girin ve her birinden sonra Enter tuşuna basın:

```fsharp
1 + 2;;
[ 1 .. 5 ] |> List.map (fun n -> n * n) |> List.sum;;
```

Yanıtlar 3 ve 55'tir. Art arda iki noktalı virgül girdinizi bitirir, \|> ise bir değeri sonraki işleve aktarır. Ardından bu adımı tamamlandı olarak işaretleyin.

## 3. Bir F# programı oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede "Konsol Uygulaması" (Console App) seçeneğini belirleyin, dili F# olarak ayarlayın, bir ad girin ve çözümü oluşturun.

## 4. Programı yazın {#write}

"Projeler" panelinden Program.fs dosyasını açın ve metnini bu satırlarla değiştirin:

```fsharp
type Shape =
    | Circle of radius: float
    | Rectangle of width: float * height: float

let area shape =
    match shape with
    | Circle radius -> System.Math.PI * radius * radius
    | Rectangle(width, height) -> width * height

for shape in [ Circle 1.0; Rectangle(2.0, 3.0) ] do
    printfn "%A has the area %.1f" shape (area shape)
```

Shape bir birleşimdir: değeri ya bir daire ya da bir dikdörtgendir. match, her durum için bir satır içerir.

## 5. Programı çalıştırın {#run}

F5 tuşuna basın. "Terminal" paneli iki şekli ve alanlarını gösterir: 3.1 ve 6.0.

## 6. Derleyicinin eksik olanı bulmasını sağlayın {#case}

Circle of radius bulunan satırın altına bu satırı ekleyin:

```fsharp
    | Square of side: float
```

OpenDevelop artık match üzerinde uyarır: Square durumu eksiktir. \| Circle radius bulunan satırın altına bu satırı ekleyin; uyarı kaybolur:

```fsharp
    | Square side -> side * side
```

Ardından bu adımı tamamlandı olarak işaretleyin.

## 7. İki dosya kullanın {#files}

Projeye sağ tıklayın, "Ekle > Yeni Öğe" komutunu seçin ve Shapes.fs adlı boş bir dosya oluşturun. for satırının üstündeki her şeyi bu dosyaya taşıyın ve dosyanın başına şunu yazın:

```fsharp
module Shapes
```

Program.fs dosyasının ilk satırı şöyle olur:

```fsharp
open Shapes
```

F#, dosyaları "Projeler" panelindeki sırayla derler; bu yüzden Shapes.fs, Program.fs dosyasının üstünde olmalıdır. Bir dosyanın bağlam menüsündeki "Yukarıya Taşı" ve "Aşağıya Taşı" sırayı değiştirir. Ardından bu adımı tamamlandı olarak işaretleyin.

## 8. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için \| Circle radius bulunan satırın solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program durunca radius üzerine gelin veya "Yerel değişkenler" paneline (Görünüm > Hata Ayıklama > Yerel değişkenler) bakın. F10 sonraki satıra geçer, F5 devam eder.

## 9. Öğrenmeye devam edin {#more}

El kitabı, F# projelerinde nelerin çalıştığını ve kodun nasıl test edilip biçimlendirileceğini anlatır.

[El kitabını aç](../../../manual/fsharp.md)

## Daha fazla bilgi {#read-more}

- [C# and F# Interactive](../../../manual/interactive.md)
