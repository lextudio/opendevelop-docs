<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Bir TypeScript programı yazın

Node.js için bir program oluşturun, çalıştırın ve hatalarını ayıklayın. Node.js yüklü olmalıdır.

Bu, IDE’deki **Bir TypeScript programı yazın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler. Web sürümünde yoktur.

## 1. Bir program oluşturun {#create}

"Dosya > Yeni > Çözüm" komutunu seçin. Pencerede "Node Project" seçeneğini belirleyin, dili TypeScript olarak ayarlayın, bir ad girin ve çözümü oluşturun.

## 2. Programı yazın {#write}

src klasöründeki index.ts dosyasını açın ve metnini bu satırlarla değiştirin:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Ad tamamlama ve hata işaretleri, bir kez yüklediğiniz TypeScript dil sunucusundan gelir. Dosyayı kaydedin, "Terminal" panelini açın, şu satırı çalıştırın ve OpenDevelop'u yeniden başlatın:

```bash
npm install -g typescript
```

Sunucu olmadan düzenleyici metni yalnızca renklendirir. Bu durumda sonraki adımı atlayın.

## 3. Derleyicinin bir hatayı bulmasını sağlayın {#type}

words listesine 7 sayısını ekleyin. İşlev yalnızca metin kabul ettiği için düzenleyici, words listesinin longest işlevine verildiği yerde bir hata işaretler. Sayıyı yeniden silin.

Ardından bu adımı tamamlandı olarak işaretleyin.

## 4. Programı çalıştırın {#run}

F5 tuşuna basın. İlk derleme TypeScript derleyicisini npm ile indirdiği için daha uzun sürer. Program "Çıktı" paneline apple yazdırır.

## 5. Kesme noktasında durun {#breakpoint}

Kesme noktası koymak için return bulunan satırın solundaki kenar boşluğuna tıklayın ve F5 tuşuna basın. Program orada durur ve "Yerel Değişkenler" paneli (Görünüm > Hata Ayıklama > Yerel Değişkenler) list değerini gösterir. F5 devam eder.

## Daha fazla bilgi {#read-more}

- [Projeler ve çözümler](../projects.md#node-projects)
- [Hata ayıklama](../debugging.md)
