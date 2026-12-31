# Birçok dosyayı birlikte çevirme

Çeviri projesi, metin içeren tüm dosyaları tek bir çalışma alanına koyar. Bir dilin her metnini, bulunduğu dosyayla birlikte tek bir listede görürsünüz ve her yerde aynı terimler kullanılır. OpenDevelop'un kendisi de böyle bir projeyle çevrilir. Tek bir dosyayı düzenlemek için [.resx dosyalarını çevirme](translator.md) sayfasına bakın.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Bir programı çevirin](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## OpenDevelop'u çevirme {#translate-opendevelop}

1. Kaynak kodu alın: `https://github.com/lextudio/OpenDevelop` deposunu klonlayın.
2. **Dosya > Aç > Proje/Çözüm** komutunu seçin ve içindeki `translations/OpenDevelop.transproj` dosyasını açın. OpenDevelop'u derlemeniz gerekmez.
3. Bir sekme dilleri ve dosyaları ve her birinin ne kadar ilerlediğini listeler. Kendiliğinden açılmazsa **Projeler** panelinde projeye sağ tıklayın ve **Çevir**'i seçin.
4. Dilinizin yanındaki **Aç** düğmesini seçin.
5. Listenin üstündeki, kişi resmi olan kutuda adınızı denetleyin. Oturum açmışsanız GitHub hesabınızdan, yoksa Git ayarlarınızdan gelir ve başka bir ad da yazabilirsiniz. Çevirdiğiniz veya incelediğiniz metinlerle birlikte çeviri dosyalarına yazılır; bu yüzden herkes okuyabilir.
6. Bir metin seçin ve listenin altındaki iki büyük kutuda özgün metni ve çeviriyi okuyun. Çeviri yanlışsa düzeltin. Ardından Ctrl+Enter tuşlarına basın veya **İncelendi, sonraki** seçeneğini seçin: metni incelendi olarak işaretler ve sonrakine geçer. Bir metni başka birine bırakmak için Ctrl+Shift+Enter tuşlarına basın veya **Atla**'yı seçin.
7. **Dosya > Tümünü Kaydet** ile kaydedin. Bu, `translations/xliff/fr.xlf` gibi dilinizin çeviri dosyasını yazar.
8. Bu dosyayı ve terimleri değiştirdiyseniz `translations/OpenDevelop.tbx` dosyasını Git ile commit edin ve bir pull request açın.

OpenDevelop'un okuduğu dosyalar derleme sırasında çeviri dosyalarından üretilir; bu yüzden değiştirilecek başka bir şey yoktur. İngilizce metinler `StringResources.resx` dosyasında ve eklentilerin `string-resources.json` dosyalarındadır.

Bir dili bitirmek zorunda değilsiniz. İncelenmiş birkaç metin içeren bir pull request de yardımcı olur. Projeyi yeniden açtığınızda Çevirmen, bıraktığınız dili, süzgeçleri ve metni gösterir.

### Git kullanmıyorsanız {#if-you-do-not-use-git}

*Henüz denenmedi: projeyi IDE'de açılmış bir ZIP dosyasından açmak. Bu yolla derlemek çalıştı.*

Önerdiğimiz yol Git ve pull request'tir: tam olarak neyi değiştirdiğinizi görürüz ve adınız geçmişte yer alır. Git kullanmıyorsanız bunun yerine dosyayı gönderebilirsiniz:

1. 1. adım yerine [kaynak kodu ZIP dosyası olarak](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) indirin ve açın.
2. 2. ile 7. arasındaki adımları yapın.
3. Dilinizin çeviri dosyasını bir ZIP dosyasına koyun. GitHub `.xlf` dosyalarını olduğu gibi kabul etmez.
4. ZIP dosyasını [dilinizin issue'sundaki](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) bir yoruma ekleyin ve kaynak kodu hangi gün indirdiğinizi söyleyin. Değişikliklerinizi sizin için ekleriz.

Dosyayı kaynak kodu indirdikten kısa süre sonra gönderin. Ne kadar beklerseniz o arada o kadar çok metin değişmiş olur.

## Üzerinde çalışacağınızı bulma {#find-what-to-work-on}

- **Buradan başlayın**, yalnızca kullanıcıların en çok gördüğü metinleri, örneğin ana menüyü ve Başlangıç Sayfası'nı gösterir. İyi bir ilk turdur.
- **İncelenenleri gizle**, bitmiş olanları dışarıda bırakır. Diğer süzgeçlerle birlikte çalışır.
- İlk kutu yalnızca metinlerin bir kısmını gösterir; örneğin çevirisi olmayan veya sorunlu olanları.
- İlk kutudaki **İncelenmedi**, henüz kimsenin denetlemediği çevirileri gösterir.
- İkinci kutu yalnızca bir dosyanın metinlerini gösterir.
- **Başvuru dili**, özgün metnin yanında başka bir dili gösterir.

## Bir çevirinin uyup uymadığını görme {#see-whether-a-translation-fits}

Kısa bir metin çoğu zaman birkaç biçimde çevrilebilir. Listenin altında karar vermeye yardımcı olanları görürsünüz:

- **Göründüğü yer**, metnin programdaki yerlerini, en fazla üç tanesini, adlandırır.
- Bir menünün metni, çevresindeki öğelerin çevirileriyle birlikte menüsünde gösterilir. Menüde birden fazla kez bulunan bir erişim tuşu işaretlenir. Metnine gitmek için bir öğeye tıklayın.
- Bir diyagram ilgili metinleri gösterir: aynı veya benzer özgün metne, aynı terime sahip olanları veya aynı alandan olanları. Nasıl ilişkili olduğunu görmek için bir kartın üzerine gelin ve oraya gitmek için tıklayın. Araç çubuğundaki ok geri döner. **Diyagram olarak göster** düğmesi diyagram ile liste arasında geçiş yapar.

Bir metin için gösterecek bir şeyi olmayan bölüm gizlenir. Araç çubuğundaki **Seçili girdinin ayrıntıları** düğmesi tümünü gizler ve yeniden gösterir.

Bazı metinlerin `&Open` gibi bir erişim tuşu veya `{0}` gibi bir yer tutucusu vardır. Onunla ne yapılacağını okumak için fareyi özgün metnin veya çevirinin kutusunda tutun.

## Bir metni kimin çevirdiğini ve kimin denetlediğini görme {#see-who-translated-a-text-and-who-checked-it}

**Durum** sütunu her metnin ne kadar ilerlediğini ve dolayısıyla ne yapılması gerektiğini gösterir:

| Durum | Ne yapılmalı |
|---|---|
| **Çevrilmemiş** | Çeviriyi yazın. |
| **Denetlenmeli** | Çeviriyi özgün metinle karşılaştırın ve örneğin özgün metin değiştiği için düzeltin. |
| **İncelenecek** | Çeviriyi okuyun ve gerekirse düzeltin. |
| **Kısmen incelendi** | Aynı. Metin, bir kişinin yalnızca bir kısmını denetlediği bir pull request ile geldi. |
| **İncelendi** | Hiçbir şey. Çeviriyi değiştirirseniz yeniden incelenmesi gerekir. |

İlk dört durumun her birinden sonra Ctrl+Enter tuşlarına basın. Listeyi, çalışma gerektiren metinler en üstte olacak şekilde sıralamak için **Durum** başlığına tıklayın.

Bu adımları küçük bir diyagram olarak görmek için fareyi bir durumun üzerinde tutun. Bulunulan adımı işaretler, bilindiği kadarıyla metni kimin çevirdiğini ve kimin incelediğini ve sırada ne yapılacağını söyler.

Araç çubuğundaki **Tüm sütunları göster**, çeviri dosyasının kaydettiklerini ayrı sütunlarda gösterir. İkisi, bir çeviriye ne kadar güvenebileceğinizi söyler:

| Sütun | Ne söyler |
|---|---|
| **Kaynak** | Çeviriyi kimin yaptığı: bir kişinin adı veya bir yapay zekâ aracının adı. **Bilinmiyor**, kimin yaptığını gösteren bir şey olmadığı anlamına gelir. Modeli bilinmeyen bir yapay zekâ aracı böyle adlandırılır. |
| **İnceleme** | Bir kişinin denetleyip denetlemediği: incelemeyi yapanın adıyla **İncelenmedi**, **Kısmen incelendi** veya **İncelendi**. |

Yapay zekâ çevirisi her zaman yapay zekâ çevirisi olarak adlandırılır. Bir kişi okuyup işaretleyene kadar normalde **İncelenecek** olarak kalır.

İstisna: bazı metinler, inceleyenin adı olmadan **İncelendi** durumundadır. Bunlar Microsoft'un aynı seçenek, komut veya özellik için yaptığı çeviriyle aynıdır ve seçili metnin notunda bağlantısı vardır.

Özgün metin değiştiğinde çevirisinin yeniden denetlenmesi gerekir.

## Çeviri dosyalarıyla çalışma {#work-with-the-translation-files}

Çevirmenler her dil için tek bir dosyada, örneğin projenin klasöründeki `xliff/fr.xlf` dosyasında çalışır. Programın tüm dosyalarının metinlerini ve ayrıca o dosyaların tutamayacağı şeyleri içerir: kaynağı, incelemeyi ve notları. Program onu okumaz. Çeviri dosyasından yazılan kendi `.resx` ve `string-resources.json` dosyalarını okur.

OpenDevelop'un kendi projesinde bunları derleme yazar ve depoda yalnızca çeviri dosyaları bulunur. OpenDevelop'a İngilizce bir metin eklerseniz **Projeler** panelinde projeye sağ tıklayın, **Çeviri Dosyalarını Güncelleştir**'i seçin ve değişen `.xlf` dosyalarını onunla birlikte commit edin.

Çeviri dosyaları standart bir biçim olan XLIFF 2.1'dir; bu yüzden XLIFF 2.1 okuyan bir çeviri aracı da onları düzenleyebilir. Bu yolla değiştirilen bir metnin kaynağı **Bilinmiyor** olur ve biri Çevirmen'de işaretleyene kadar **İncelenmedi** sayılır.

## Aynı terimleri kullanma {#use-the-same-terms}

Terimler sağdadır. Her birinin tercih edilen bir çevirisi vardır ve izin verilen başka çevirileri, sözcüğün biçimleri ve kullanılmaması gereken çevirileri olabilir.

- İçindeki terimleri görmek için bir metin seçin.
- Bir terim seçin ve onu kullanan tüm metinleri görmek için süzgeç düğmesini seçin. Liste ayrıca kaçının terime uymadığını söyler.
- Bir terimin tercih edilen çevirisini değiştirin; Çevirmen eskisini içeren metinleri, yanında yeni metinle listeler. Olduğu gibi bırakılacakların kutusunu temizleyin ve **Seçilenleri değiştir**'i seçin.
- Rusça veya Fince gibi ek alan bir dil için sözcüğün hiç değişmeyen kısmını bir sözcük biçimi olarak girin.

Terimler, diğer çeviri araçlarının da okuduğu standart bir biçim olan bir TBX dosyasındadır. İçe aktarma düğmesi, metinlerinizin kullandığı başka bir TBX dosyasının terimlerini devralır.

## Kendi uygulamanız için proje oluşturma {#make-a-project-for-your-own-app}

**Dosya > Yeni > Çözüm** komutunu seçin ve **Translation Project** seçin. `.transproj` dosyası çevrilecek dosyaları adlandırır:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Özgün metinleri içeren dosyaları adlandırır. `Text.resx` için `Text.fr.resx` gibi çeviriler adlarına göre bulunur ve eksik bir dosya ilk çevirisiyle oluşturulur. `<Languages>` dilleri listeler, örneğin `de;fr`. Boş olduğunda proje, dosyalarının sahip olduğu dillere sahiptir.

`<XliffFolder>` çeviri dosyalarının klasörünü adlandırır. Yeni bir projede vardır. Eski bir projenin `<PropertyGroup>` öğesine şu satırı ekleyin:

```xml
<XliffFolder>xliff</XliffFolder>
```

Onsuz projenin çeviri dosyaları olmaz ve Çevirmen bir metni kimin çevirip kimin denetlediğini göstermez.

### İki tür dosyayı aynı tutma {#keep-both-kinds-of-files-the-same}

Şablondan oluşturulan bir projede çeviri dosyalarını ve programın dosyalarını depoya koyun. Çevirmen'de bir dili kaydetmek ikisini de yazar. Elle yapmak için **Projeler** panelinde projeye sağ tıklayın:

- **Çeviri Dosyalarını Güncelleştir**, örneğin yeni commit'ler çektikten sonra, programın dosyalarında eklenen, değiştirilen veya kaldırılan metinleri devralır.
- **Program Dosyalarını Yaz**, örneğin bir `.xlf` dosyasını başka bir araçla düzenledikten sonra, programın dosyalarını çeviri dosyalarından yazar.

Bir çeviri iki yerde de değiştirildiyse programın dosyasındaki metin korunur ve yeniden denetlenmesi gerekir. Diğeri metnin notundadır.

### Yalnızca çeviri dosyalarını saklama {#keep-only-the-translation-files}

[LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) paketiyle derleme, OpenDevelop'un kendi projesindeki gibi diğer dillerin `.resx` dosyalarını üretir. O zaman depoda yalnızca `.xlf` dosyaları bulunur. Paket bir önizleme sürümüdür. **Translation Project** şablonu onu kullanmaz; bu yüzden projeyi elle değiştirin:

1. Programınızın zaten çevirileri varsa `.xlf` dosyalarının hepsini içermesi için önce **Çeviri Dosyalarını Güncelleştir**'i seçin. `.xlf` dosyalarını commit edin, ardından `Texts.fr.resx` gibi diğer dillerin eski dosyalarını silin. Kalırlarsa programın derlemesi MSB3577 hatasıyla durur, çünkü her dil iki kez bulunur.
2. SDK'yı ve sürümünü `.transproj` dosyasının ilk satırında adlandırın ve dilleri listeleyin. Bu örnek, programın `App` klasörünün yanındaki bir `translations` klasöründedir:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>`, özgün metinli tüm dosyaları altında bulunduran klasördür.
3. Bu hedefi programın proje dosyasına ekleyin. `Link` içindeki klasör, özgün `.resx` dosyasının bulunduğu klasördür:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Programı derleyin ve çevirileri gösterdiğini denetleyin. Derleme, diğer dillerin dosyalarını çeviri projesinin klasöründeki `obj/culture` altına yazar.

SDK OpenDevelop'ta vardır. `dotnet build` onu nuget.org'dan alır ve .NET 10 veya üstünü gerektirir.

### Başka bir projenin terimlerini kullanma {#use-the-terms-of-another-project}

Bir eklenti, genişlettiği programla aynı sözcükleri kullanmalıdır. SDK ile çeviri projesi programın çeviri projesine başvurabilir:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Diğer projenin terimleri burada da sayılır. Yalnızca orada değiştirilebilirler.
- Bir terim yalnızca tek bir projeye aittir. Bir sözcük iki listede de varsa derleme onu adlandıran LXTR005 hatasıyla durur. Kendi listenizden kaldırın.
- `<Languages>` olmadan proje diğerinin dillerine sahiptir.
- Diğer projenin metinleri orada kalır. Burada ne derlenir ne de sayılır.

Bu, SDK'nın 0.1.0-preview.12.1 veya sonraki bir sürümünü gerektirir.
