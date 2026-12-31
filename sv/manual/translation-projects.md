# Översätt många filer tillsammans

Ett översättningsprojekt samlar alla filer med texter i en enda arbetsyta. Du ser varje text på ett språk i en lista, med filen den finns i, och samma termer används överallt. OpenDevelop självt översätts med ett sådant. För att redigera en enstaka fil, se [Översätt .resx-filer](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Översätt ett program](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Översätt OpenDevelop {#translate-opendevelop}

1. Hämta källkoden: klona `https://github.com/lextudio/OpenDevelop`.
2. Välj **Arkiv > Öppna > Projekt/lösning** och öppna `translations/OpenDevelop.transproj` i den. Du behöver inte bygga OpenDevelop.
3. En flik listar språken och filerna, och hur långt var och en har kommit. Om den inte öppnas av sig själv högerklickar du på projektet i panelen **Projekt** och väljer **Översätt**.
4. Välj **Öppna** bredvid ditt språk.
5. Kontrollera ditt namn ovanför listan, i rutan med bilden av en person. Det kommer från ditt GitHub-konto när du är inloggad, annars från dina Git-inställningar, och du kan skriva ett annat. Det skrivs in i översättningsfilerna tillsammans med det du översätter eller granskar, så alla kan läsa det.
6. Markera en text och läs originalet och översättningen i de två stora rutorna under listan. Rätta översättningen om den är fel. Tryck sedan på Ctrl+Retur, eller välj **Granskad, nästa**: det markerar texten som granskad och går till nästa. För att lämna en text till någon annan trycker du på Ctrl+Skift+Retur eller väljer **Hoppa över**.
7. Spara med **Arkiv > Spara alla**. Detta skriver översättningsfilen för ditt språk, till exempel `translations/xliff/fr.xlf`.
8. Committa filen med Git, och `translations/OpenDevelop.tbx` om du har ändrat termer, och öppna en pull request.

De filer som OpenDevelop läser skapas från översättningsfilerna när det byggs, så det finns inget annat att ändra. De engelska texterna finns i `StringResources.resx` och i tilläggens `string-resources.json`-filer.

Du behöver inte göra klart ett språk. En pull request med några granskade texter hjälper också. När du öppnar projektet igen visar Översättaren språket, filtren och texten där du slutade.

### Om du inte använder Git {#if-you-do-not-use-git}

*Inte provat ännu: att öppna projektet från en uppackad ZIP-fil i utvecklingsmiljön. Att bygga det på det sättet fungerade.*

Git och en pull request är det sätt som vi rekommenderar: vi ser exakt vad du har ändrat, och ditt namn finns i historiken. Om du inte använder Git kan du skicka filen i stället:

1. I stället för steg 1 laddar du ned [källkoden som en ZIP-fil](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) och packar upp den.
2. Gör steg 2 till 7.
3. Lägg översättningsfilen för ditt språk i en ZIP-fil. GitHub tar inte emot `.xlf`-filer som de är.
4. Bifoga ZIP-filen i en kommentar i [ärendet för ditt språk](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22), och ange vilken dag du laddade ned källkoden. Vi lägger in dina ändringar åt dig.

Skicka filen snart efter att du laddade ned källkoden. Ju längre du väntar, desto fler texter har ändrats under tiden.

## Hitta vad du kan arbeta med {#find-what-to-work-on}

- **Börja här** visar endast de texter som användarna ser mest, till exempel huvudmenyn och startsidan. Det är en bra första omgång.
- **Dölj granskade** utelämnar det som är klart. Det fungerar tillsammans med de andra filtren.
- Den första rutan visar bara några av texterna, till exempel de utan översättning eller med ett problem.
- **Inte granskad** i den första rutan visar de översättningar som ingen har kontrollerat ännu.
- Den andra rutan visar bara texterna i en fil.
- **Referensspråk** visar ett annat språk bredvid originalet.

## Se om en översättning passar {#see-whether-a-translation-fits}

En kort text kan ofta översättas på flera sätt. Under listan ser du sådant som hjälper dig att avgöra:

- **Var den visas** anger de platser i programmet där texten finns, upp till tre.
- En menytext visas i sin meny, med översättningarna av objekten runt omkring. En snabbtangent som menyn har mer än en gång markeras. Klicka på ett objekt för att gå till dess text.
- Ett diagram visar relaterade texter: de med samma eller liknande original, med samma term eller från samma område. Peka på ett kort för att se hur det är relaterat, och klicka på det för att gå dit. Pilen i verktygsfältet går tillbaka. Knappen **Visa som diagram** växlar mellan diagrammet och en lista.

En del som inte har något att visa för en text döljs. Knappen **Information om den valda posten** i verktygsfältet döljer alltihop och visar det igen.

Vissa texter har en snabbtangent, till exempel `&Open`, eller en platshållare, till exempel `{0}`. Vila musen på rutan för originalet eller översättningen för att läsa vad du ska göra med den.

## Se vem som har översatt en text och vem som har kontrollerat den {#see-who-translated-a-text-and-who-checked-it}

Kolumnen **Tillstånd** visar hur långt varje text har kommit, och därmed vad som återstår att göra:

| Tillstånd | Vad du ska göra |
|---|---|
| **Inte översatt** | Skriv översättningen. |
| **Osäker** | Jämför översättningen med originalet och rätta den, till exempel för att originaltexten har ändrats. |
| **Att granska** | Läs översättningen och rätta den vid behov. |
| **Delvis granskad** | Detsamma. Texten kom med en pull request där en person bara kontrollerade en del. |
| **Granskad** | Ingenting. Om du ändrar översättningen måste den granskas igen. |

Efter vart och ett av de fyra första trycker du på Ctrl+Retur. Klicka på rubriken **Tillstånd** för att sortera listan, med de texter som behöver arbete först.

Vila musen på ett tillstånd för att se dessa steg som ett litet diagram. Det markerar det aktuella steget och anger vem som översatte och vem som granskade texten, så långt det är känt, och vad som ska göras härnäst.

**Visa alla kolumner** i verktygsfältet visar det som översättningsfilen registrerar, i separata kolumner. Två av dem talar om hur mycket du kan lita på en översättning:

| Kolumn | Vad den säger |
|---|---|
| **Ursprung** | Vem som gjorde översättningen: namnet på en person, eller namnet på ett AI-verktyg. **Okänt** betyder att inget visar vem som gjorde den. Ett AI-verktyg vars modell inte är känd namnges som sådant. |
| **Granskning** | Om en person har kontrollerat den: **Inte granskad**, **Delvis granskad** eller **Granskad**, med granskarens namn. |

En översättning gjord av AI anges alltid som en sådan. Den förblir normalt **Att granska** tills en person har läst den och markerat den.

Undantaget: vissa texter är **Granskad** utan namn på någon granskare. De är desamma som Microsofts översättning av samma alternativ, kommando eller egenskap, och anteckningen för den markerade texten har länken till den.

När originaltexten ändras måste översättningen kontrolleras igen.

## Arbeta med översättningsfilerna {#work-with-the-translation-files}

Översättare arbetar med en fil för varje språk, till exempel `xliff/fr.xlf` i projektets mapp. Den har texterna från programmets alla filer, och även det som de filerna inte kan rymma: ursprunget, granskningen och anteckningarna. Programmet läser den inte. Det läser sina egna `.resx`- och `string-resources.json`-filer, som skrivs från översättningsfilen.

I OpenDevelops eget projekt skriver bygget dem, och endast översättningsfilerna finns i lagringsplatsen. Om du lägger till en engelsk text i OpenDevelop högerklickar du på projektet i panelen **Projekt**, väljer **Uppdatera översättningsfiler** och committar de ändrade `.xlf`-filerna tillsammans med den.

Översättningsfilerna är XLIFF 2.1, ett standardformat, så ett översättningsverktyg som läser XLIFF 2.1 kan också redigera dem. Ursprunget för en text som ändrats på det sättet är **Okänt**, och den räknas som **Inte granskad** tills någon markerar den i Översättaren.

## Använd samma termer {#use-the-same-terms}

Termerna finns till höger. Var och en har en föredragen översättning och kan ha andra som är tillåtna, former av ordet och översättningar som inte får användas.

- Markera en text för att se termerna i den.
- Markera en term och välj filterknappen för att se alla texter som använder den. Listan anger också hur många av dem som inte följer termen.
- Ändra den föredragna översättningen av en term så listar Översättaren de texter som har den gamla, med den nya texten bredvid. Avmarkera rutan för dem som ska lämnas orörda och välj **Ersätt markerade**.
- För ett språk med ändelser, till exempel ryska eller finska, anger du den del av ordet som aldrig ändras som en ordform.

Termerna finns i en TBX-fil, ett standardformat som även andra översättningsverktyg läser. Importknappen tar över de termer ur en annan TBX-fil som dina texter använder.

## Skapa ett projekt för din egen app {#make-a-project-for-your-own-app}

Välj **Arkiv > Nytt > Lösning** och välj **Translation Project**. Filen `.transproj` namnger de filer som ska översättas:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Den namnger filerna med originaltexterna. Översättningarna, till exempel `Text.fr.resx` för `Text.resx`, hittas via sina namn, och en fil som saknas skapas med sin första översättning. `<Languages>` listar språken, till exempel `de;fr`. När den är tom har projektet de språk som dess filer har.

`<XliffFolder>` namnger mappen för översättningsfilerna. Ett nytt projekt har den. Lägg till den här raden i en `<PropertyGroup>` i ett äldre:

```xml
<XliffFolder>xliff</XliffFolder>
```

Utan den har projektet inga översättningsfiler, och Översättaren visar inte vem som översatt och vem som kontrollerat en text.

### Håll de två slagen av filer lika {#keep-both-kinds-of-files-the-same}

I ett projekt från mallen lägger du översättningsfilerna och programmets filer i lagringsplatsen. Att spara ett språk i Översättaren skriver båda. För att göra det för hand högerklickar du på projektet i panelen **Projekt**:

- **Uppdatera översättningsfiler** tar över texter som har lagts till, ändrats eller tagits bort i programmets filer, till exempel efter att du har hämtat nya commits.
- **Skriv programfiler** skriver programmets filer från översättningsfilerna, till exempel efter att du har redigerat en `.xlf`-fil med ett annat verktyg.

Om en översättning har ändrats på båda ställena behålls texten i programmets fil och måste kontrolleras igen. Den andra finns i textens anteckning.

### Behåll endast översättningsfilerna {#keep-only-the-translation-files}

Med paketet [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk) skapar bygget `.resx`-filerna för de andra språken, som i OpenDevelops eget projekt. Då finns endast `.xlf`-filerna i lagringsplatsen. Paketet är en förhandsversion. Mallen **Translation Project** använder det inte, så ändra projektet för hand:

1. Om ditt program redan har översättningar väljer du först **Uppdatera översättningsfiler**, så att `.xlf`-filerna har alla. Committa `.xlf`-filerna och ta sedan bort de gamla filerna för de andra språken, till exempel `Texts.fr.resx`. Om de finns kvar stoppar bygget av programmet med felet MSB3577, eftersom varje språk finns två gånger.
2. Ange SDK:t och dess version på första raden i `.transproj`-filen och lista språken. Det här exemplet ligger i en mapp `translations` bredvid programmets mapp `App`:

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

   `<TranslationRoot>` är en mapp som har alla filer med originaltexter under sig.
3. Lägg till det här målet i programmets projektfil. Mappen i `Link` är den som har den ursprungliga `.resx`-filen:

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

4. Bygg programmet och kontrollera att det visar översättningarna. Bygget skriver filerna för de andra språken under `obj/culture` i översättningsprojektets mapp.

OpenDevelop har SDK:t i sig. `dotnet build` hämtar det från nuget.org och kräver .NET 10 eller senare.

### Använd termerna från ett annat projekt {#use-the-terms-of-another-project}

Ett tillägg bör använda samma ord som programmet som det utökar. Med SDK:t kan dess översättningsprojekt referera till programmets:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Termerna från det andra projektet räknas här också. De kan bara ändras där.
- En term tillhör endast ett projekt. Om ett ord finns i båda listorna stoppar bygget med felet LXTR005, som namnger det. Ta bort det från din egen lista.
- Utan `<Languages>` har projektet det andras språk.
- Texterna i det andra projektet stannar där. De varken byggs eller räknas här.

Detta kräver version 0.1.0-preview.12.1 av SDK:t eller en senare.
