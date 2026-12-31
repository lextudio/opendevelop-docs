# Projekt och lösningar

En **lösning** grupperar projekten som hör ihop, och ett **projekt** bygger ett program eller bibliotek. Panelen **Projekt** visar båda som ett träd: lösningen, dess projekt och varje projekts filer och beroenden. Om panelen inte är synlig öppnar du den från menyn **Visa**.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Öppna ett projekt som du redan har](walkthroughs/open-existing-project.md), [Arbeta med flera projekt](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Öppna en lösning {#open-a-solution}

Välj **Arkiv > Öppna > Projekt/lösning** (Ctrl+Skift+O) och markera en lösningsfil (`.sln` eller `.slnx`) eller en projektfil. En projektfil öppnas i en egen lösning. Hur du skapar en ny beskrivs i [Ditt första projekt](first-project.md).

### När OpenDevelop redan är öppet {#choose-a-window}

Från 6.0.1: om du startar OpenDevelop igen med filer att öppna, till exempel med en filhanterare eller på kommandoraden, frågar det **I vilket fönster ska** de **öppnas**. Välj ett av de öppna fönstren eller **Nytt fönster** och klicka på **OK**. **Avbryt** öppnar ingenting. En lösning, ett projekt eller en mapp öppnas alltid i ett eget fönster.

## Projekt måste vara i SDK-stil {#sdk-style}

OpenDevelop stöder endast projekt i SDK-stil. Filen för ett sådant projekt anger en SDK, vanligtvis på första raden:

```xml
<Project Sdk="Microsoft.NET.Sdk">
```

En gammal projektfil har en `ToolsVersion`, importerar själv filer som `Microsoft.CSharp.targets` och listar varje källfil. Den har ofta en `packages.config` bredvid sig. Ett sådant projekt stöds inte, även om en del av det verkar fungera. Konvertera det först:

- **Med ett verktyg:** be moderniseringsagenten i GitHub Copilot i Visual Studio på Windows att konvertera dina projekt till SDK-stil. Den flyttar också `packages.config` till paketreferenser. Se [Konvertering till SDK-stil](https://learn.microsoft.com/en-us/dotnet/core/porting/github-copilot-upgrade/dotnet-scenarios-and-skills#sdk-style-conversion) i Microsofts dokumentation. Den äldre .NET Upgrade Assistant är inaktuell.
- **För hand:** skapa ett nytt projekt av samma typ och lägg till dina källfiler, paket och referenser i det. Microsoft beskriver [projektfilen](https://learn.microsoft.com/en-us/dotnet/core/project-sdk/overview#project-files).

Jag har inte provat verktyget.

C++-projekt (`.vcxproj`) är undantaget. De kräver ett tillägg och fungerar endast på Windows: se [C++-projekt](cpp-projects.md).

## Öppna en mapp {#open-a-folder}

**Arkiv > Öppna > Öppna mapp** öppnar en mapp som inte behöver någon lösning. Panelen **Projekt** visar då en **Mappvy** med dess filer, utan `node_modules`, och panelens rubrik anger det. Panelens knapp **Växla mellan lösningar och tillgängliga vyer** växlar mellan mappen och de lösningar som hittades i den.

Mappvyn följer filer och mappar som andra program skapar, byter namn på eller tar bort, så du behöver inte använda **Uppdatera**. Jag kontrollerade detta på macOS med Apple Silicon, inte på Windows eller Linux.

## Filbaserade C#-appar {#file-based-apps}

En enskild `.cs`-fil med `#:`-direktiv, som `dotnet run` kör utan projekt, fungerar i utvecklingsmiljön. Öppna dess mapp och sedan filen: redigeraren analyserar den som ett sådant program. **Bygg > Bygg filbaserad app** bygger den, och **Bygg > Konvertera filbaserad app till projekt** skriver ett projekt i en mapp bredvid filen och behåller filen.

Filen behöver inget direktiv: en `.cs`-fil som har instruktioner på toppnivå eller en statisk `Main`-metod fungerar också, om inte dess mapp eller en överordnad mapp har ett C#-projekt (`.csproj` eller `.shproj`). Filen hör då till det projektet.

| För att göra detta | Kommando |
|---|---|
| Felsöka filen, med brytpunkter | F5, eller **Felsök filbaserad app** på redigerarens högerklicksmeny |
| Köra den i panelen **Terminal** | Ctrl+F5 (Alt+F5 på macOS), eller **Kör filbaserad app** på redigerarens högerklicksmeny |

De två kommandona på högerklicksmenyn fungerar också utan en öppen mapp, eller medan en lösning är öppen. När en lösning är öppen startar F5 lösningen.

I en öppen mapp startar F5 och Ctrl+F5 filen i den aktiva redigeraren. Om filen inte kan köras för sig letar de efter ett annat program i mappen, till exempel den enda `.cs`-filen av det här slaget på dess översta nivå. Om det finns flera ber OpenDevelop dig att öppna den som ska köras.

Om du vill ge programmet argument eller miljövariabler väljer du **Felsök > Startinställningar för filbaserad app**. Då öppnas en fil bredvid programmet, till exempel `hello.run.json` för `hello.cs`. Ange `commandLineArgs` där. F5 och Ctrl+F5 använder den.

Jag provade detta med ett litet program i en testversion av 6.0.0 på macOS med Apple Silicon: brytpunkt, variabler och utdata fungerade. Jag provade argumenten med utvecklingsmiljöns automatisering. Jag provade inte Windows och Linux.

## Node-projekt {#node-projects}

OpenDevelop har också Node-projekt (`.nodeproj`). I en mapp med en `package.json` erbjuder **Växla mellan lösningar och tillgängliga vyer** att skapa ett.

Ett nytt projekt läses in på macOS. Jag kontrollerade inte Windows och Linux.

## Lägg till i ett projekt {#add-to-a-project}

Menyn **Projekt** och högerklicksmenyn i panelen **Projekt** har samma kommandon under **Lägg till**:

| För att göra detta | Kommando |
|---|---|
| Skapa ett projekt i lösningen | **Lägg till > Nytt projekt** |
| Skapa en fil från en mall, till exempel en klass | **Lägg till > Nytt objekt** |
| Skapa en tom fil eller mapp | **Lägg till > Ny fil**, **Lägg till > Ny mapp** |
| Använda en fil eller mapp som redan finns | **Lägg till > Lägg till befintlig fil**, **Lägg till > Lägg till befintlig mapp** |

Vissa kommandon visas endast där de är meningsfulla. **Lägg till > Nytt projekt** finns till exempel för en lösning.

Från 6.0.1 har **Lägg till > Nytt objekt** mallar för **WPF-fönster**, **WPF-användarkontroll**, **WPF-sida** och **WPF-resursordlista**, samt för **Windows-formulär** och **Windows Forms-användarkontroll**, i C# och Visual Basic. De står överst i listan, och bara i ett projekt som använder WPF eller Windows Forms (`UseWPF` eller `UseWindowsForms`). En ny C#-fil får projektets rotnamnområde följt av mapparnas namn.

En ny mapp visas direkt i panelen, och du skriver dess namn på dess rad, på samma sätt som när du [byter namn](#rename) på något.

### Släpp, kopiera och flytta filer {#drop-and-paste}

Du kan föra in filer i ett projekt med musen eller Urklipp:

- **Från Utforskaren eller Finder:** släpp filer eller mappar på ett projekt, en mapp eller en fil i panelen **Projekt**, eller kopiera dem där och klistra in dem i panelen. OpenDevelop kopierar dem till projektet.
- **Inom panelen:** dra en fil till en annan mapp för att flytta den. Håll ned Ctrl för att kopiera den. En fil som du drar till ett annat projekt kopieras.
- **Med tangentbordet:** Ctrl+X, Ctrl+C och Ctrl+V fungerar i panelen.

När du släpper en fil på en annan fil i projektet frågar OpenDevelop var den ska placeras. **Under den filen** gör att den hör till den filen, på samma sätt som `Form1.Designer.cs` hör till `Form1.cs`. **I dess mapp** placerar den bredvid filen.

En fil med samma namn ersätts endast efter en fråga. När du flyttar, byter namn på, kopierar, exkluderar, inkluderar eller tar bort ett formulär eller ett fönster följer dess designerfil och resursfiler med.

Panelen visar också alla filer i ett projekt, till exempel Razor-sidor, formatmallar och bilder.

Det här avsnittet bygger på källkoden och versionsinformationen. Jag har inte provat det.

Panelen följer filer som ett annat program skapar eller tar bort i en projektmapp. Du kan också högerklicka i panelen och välja **Uppdatera** för att läsa in trädet från disken igen.

### Ange hur en fil byggs {#file-properties}

Markera en fil i panelen **Projekt**. Panelen **Egenskaper** har de här inställningarna för filen:

- **Byggåtgärd** anger vad bygget gör med filen, till exempel `Compile`, `Content`, `Resource` eller `None`. Listan innehåller projektets åtgärder.
- **Kopiera till utdatamapp** anger om filen kopieras till platsen bredvid programmet.
- **Anpassat verktyg** och **Namnrymd för anpassat verktyg** anger verktyget som skapar kod från filen, till exempel för [textmallar](text-templates.md).

En ändring skrivs direkt till projektfilen. Detta gäller inte C++-projekt. Jag har inte provat det än.

## Visa typerna och medlemmarna i en fil {#types-in-a-file}

Du kan expandera en C#-fil i ett projekt i panelen **Projekt**. Under den finns dess typer, och under en typ dess medlemmar.

- Dubbelklicka på en typ eller medlem för att öppna filen på den raden. Ett enkelt klick markerar den bara.
- Dubbelklicka på själva filen för att öppna den, som tidigare.
- Retur öppnar också den markerade filen. Jag har inte provat den här tangenten än.

Listan följer redigeraren: när du ändrar koden är den uppdaterad en kort stund efter att du har slutat skriva. Du behöver inte spara filen.

Kod som `#if` utelämnar i projektets aktuella konfiguration finns inte i listan. En fil med endast instruktioner på toppnivå har inga typer att visa. Filer som hör ihop, till exempel `Form1.Designer.cs`, ligger kvar under sin huvudfil, ovanför typerna.

Jag provade detta med klasser, poster (records), uppräkningar och gränssnitt i en testversion av 6.0.0 på macOS med Apple Silicon, med utvecklingsmiljöns automatisering. OpenDevelop-utvecklarna provade det på Windows. För en kompilerad sammansättning, se [Hitta en typ eller en medlem](assemblies.md#find-a-type).

## Ta bort filer {#delete}

Högerklicka på en fil eller mapp i panelen **Projekt** och välj **Ta bort**. Första gången frågar OpenDevelop också vart borttagna filer ska: **Flytta till Papperskorgen** eller **Ta bort permanent**. **Avbryt** tar inte bort något, och frågan visas igen nästa gång. På macOS och Linux är det systemets papperskorg.

OpenDevelop kommer ihåg ditt svar. Om du vill ändra det använder du **Använd Papperskorgen när filer tas bort** i **Verktyg > Inställningar > Allmänt > Läs in/spara**. Om Papperskorgen inte tar emot en fil ligger filen kvar där den är.

I mappvyn fungerar **Byt namn** och **Ta bort** för filer. Menyn för en mapp har dem inte.

Delete-tangenten gör samma sak för det som du har markerat, även för flera filer samtidigt. På en Mac är det tangenten med texten ”delete”. En mapp finns kvar i panelen när dess sista fil tas bort.

**Visa alla filer** i panelens verktygsfält visar också filerna som inte hör till projektet. Lägg till en genom att högerklicka på den och välja **Inkludera i projekt**. Jag provade knappen, och kommandot för Delete-tangenten med den sista filen i en mapp, i en testversion av 6.0.0 på macOS med utvecklingsmiljöns automatisering. Jag provade inte själva tangenten, flera filer eller **Inkludera i projekt**.

Jag provade **Ta bort** på menyn på macOS med Apple Silicon, inte på Windows eller Linux.

## Ta bort en fil som saknas {#missing-files}

Ett projekt kan ange en fil som inte längre finns på disken. Om du vill ta ut den ur projektet högerklickar du på den i panelen **Projekt** och väljer **Ta bort** eller **Ta bort från projekt**. Jag provade **Ta bort** på macOS.

## Referenser och paket {#references-and-packages}

**Projekt > Lägg till referens** lägger till ett annat projekt eller en sammansättning i det markerade projektet. **Projekt > Hantera paket** installerar NuGet-paket; se [Bygga](building.md#packages).

## Startprojektet {#the-startup-project}

När du kör och felsöker startas **startprojektet**. Högerklicka på ett projekt och välj **Ange som uppstartsprojekt** för att ändra det. När en lösning har mer än ett program högerklickar du på lösningen och väljer **Konfigurera startprojekt**.

F5 (felsöka) och Ctrl+F5 (köra utan felsökaren) startar alltid startprojektet, oavsett vad som är markerat i panelen **Projekt**.

På Windows håller Ctrl+F5 fönstret för ett konsolprogram öppet tills du trycker på en tangent. Jag har inte provat detta. På macOS och Linux körs programmet i panelen **Terminal**, om du inte stänger av **Kör konsolprogram i Terminal-fönstret, som tar emot deras indata** i **Verktyg > Inställningar > Felsökning**.

F5 felsöker varje projekt som är inställt på **Starta**, inte bara det första. **Stoppa** avslutar alla, och **Starta om** bygger och startar alla igen. Se [Felsök flera program](debugging.md#debug-several-programs). Endast en webbsida och en Android-app felsöks per körning; de andra sidorna öppnas i din vanliga webbläsare, och ytterligare en Android-app körs utan felsökaren. Utdata för Felsök anger vilken sida som inte felsöks.

Jag provade F5 och **Stoppa** med två konsolprojekt på macOS med Apple Silicon, och F5 och Ctrl+F5 med en fil eller lösningen markerad på Windows, med testversioner av 6.0.0. Jag provade inte **Starta om**, webbsidor eller Android-appar.

Kommandona **Kör projekt** och **Kör projekt utan felsökare** på samma meny startar ett projekt, oavsett vilket som är startprojektet.

## Dockerfile och Containerfile {#dockerfile-and-containerfile}

En fil med namnet `Dockerfile` eller `Containerfile` är en av filerna i ett projekt. Andra filer utan filnamnstillägg, till exempel `README` och `Makefile`, är det inte.

En `Dockerfile` som jag skrev i mappen för ett konsolprojekt utanför utvecklingsmiljön visades av sig själv.

## Delade projekt {#shared-projects}

Ett delat projekt (`.shproj`) innehåller källfiler som andra projekt kompilerar som sina egna. Det har inga egna utdata. OpenDevelop läser in det: det visas i panelen **Projekt** med sina filer, och ett projekt som importerar dess `.projitems`-fil bygger dem. Jag provade detta med ett konsolprojekt på macOS; filerna skrevs för hand och skapades inte i utvecklingsmiljön.

## Redigera projektfilen {#edit-the-project-file}

Högerklicka på ett projekt och välj **Redigera projektfil** för att ändra dess `.csproj` i redigeraren. **Projekt > Projektalternativ** visar projektets inställningar i ett fönster; se [Alternativ för ett projekt](building.md#project-options). Välj **Egenskaper** för att se det markerade objektets egenskaper.

När du ändrar en fil som ett projekt importerar, till exempel `Directory.Build.props`, `Directory.Build.targets` eller `Directory.Packages.props`, börjar ändringen gälla utan omstart från 6.0.1. Det fungerar även för en ny fil med något av dessa namn och för en ändring som gjorts av Git eller en annan redigerare. OpenDevelop kontrollerar dessa filer när du återvänder till dess fönster, när du sparar en av dem och efter ett Git-kommando i IDE:t. För ändringar utifrån måste **Identifiera externa ändringar i filer** i **Verktyg > Inställningar > Allmänt > Läs in/spara** vara aktiverat, vilket det är som standard.

## Hitta filerna på disken {#find-the-files-on-disk}

Högerklicka på ett projekt eller en fil för de här kommandona:

- **Öppna mapp i Utforskaren** visar mappen i din filhanterare. Från 6.0.1 heter det på macOS **Öppna mapp i Finder** och på Linux **Öppna mapp i filhanteraren**.
- **Öppna utdatamapp** visar var bygget skriver programmet.
- **Öppna i terminal** startar en terminal i den mappen.

De två första kommandona använder systemets filhanterare. Jag har inte provat dem på macOS och Linux.

## Byt namn {#rename}

Högerklicka på en fil, en mapp, ett projekt eller en lösningsmapp i panelen **Projekt** och välj **Byt namn**. F2 gör samma sak för det markerade objektet, och du kan också byta namn på lösningen. Dess inställningsfil får då också det nya namnet.

Du skriver det nya namnet på raden i trädet:

- Det aktuella namnet är markerat, för en fil endast delen före den första punkten.
- Retur godkänner det nya namnet, och det gör även ett klick någon annanstans. Esc behåller det gamla.
- Ett namn som inte är möjligt markeras medan du skriver, med orsaken under det. Retur gör då ingenting. Om du lämnar raden behålls det gamla namnet, och statusfältet visar varför.

Jag har inte provat att skriva där än.

En fil som är öppen i redigeraren förblir öppen under sitt nya namn, med de ändringar som du inte har sparat. Ett nytt namn som en annan fil redan har ändrar ingenting.

Endast filen får det nya namnet. Hur du byter namn på en klass i alla filer som använder den beskrivs i [redigeraren](editor.md#rename).

Med testversioner av 6.0.0 bytte jag namn på en lösning, en fil, en öppen fil med osparade ändringar och en mapp på macOS med Apple Silicon, med utvecklingsmiljöns automatisering. Jag provade inte Linux.
