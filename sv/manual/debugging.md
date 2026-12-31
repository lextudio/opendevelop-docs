---
description: Felsök ett .NET-program i OpenDevelop. Brytpunkter, stegning, variabler, bevakningar, anslutning till en process och startprofiler, med kortkommandona.
---

# Felsökning

På den här sidan används ett litet program. Om du vill följa med skapar du en konsolapp som i [Ditt första projekt](first-project.md) och ersätter innehållet i `Program.cs`:

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    total += i;
}
Console.WriteLine(total);
```

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Lär dig C#](walkthroughs/learn-csharp.md), [Ditt första konsolprogram](walkthroughs/first-console-program.md), [Skriv ett TypeScript-program](walkthroughs/first-node-program.md), [Avancerad felsökning](walkthroughs/advanced-debugging.md).
<!-- /walkthroughs -->

## Stanna på en rad {#stop-at-a-line}

1. Klicka i marginalen till vänster om `total += i;`, eller placera markören på raden och tryck på F9. En röd markering visar brytpunkten.
2. Tryck på F5. Programmet startar och stannar innan det kör den raden.
3. Titta på panelen **Lokala variabler**: `total` är 0 och `i` är 1.
   ![Programmet har stannat vid brytpunkten och panelen visar variablerna](../../manual/images/debugging.png)

4. Tryck på F10 för att köra raden. `total` blir 1.
5. Tryck på F5 för att fortsätta tills brytpunkten nås igen, eller på Skift+F5 för att avsluta programmet.

## Kommandon {#commands}

| För att göra detta | Kommando | Kortkommando |
|---|---|---|
| Starta i felsökaren | **Felsök > Kör** | F5 |
| Starta utan felsökaren | **Felsök > Kör utan felsökare** | Ctrl+F5 (Alt+F5 på macOS) |
| Sätta eller ta bort en brytpunkt | **Felsök > Växla brytpunkt** | F9 |
| Köra raden | **Felsök > Stega över** | F10 |
| Gå in i metoden som raden anropar | **Felsök > Stega in** | F11 |
| Slutföra metoden och stanna i anroparen | **Felsök > Stega ut** | Skift+F11 |
| Köra till nästa brytpunkt | **Felsök > Fortsätt felsökningen** | F5 |
| Stoppa ett program som körs där det är | **Felsök > Bryt** | |
| Avsluta programmet | **Felsök > Stoppa process** | Skift+F5 |
| Avsluta felsökningen och låta programmet köra vidare | **Felsök > Koppla från** | |

När programmet har stannat innehåller redigerarens snabbmeny också **Kör till markören** och **Ange aktuell instruktion**.

Från 6.0.1 kör Ctrl+F10 (Cmd+F10 på macOS) fram till markörens rad medan du felsöker. Från 6.0.1 ligger dessutom dokument i egna fönster och flikgrupper kvar där de är när felsökningen startar eller avslutas, och tangentbordet går tillbaka till dokumentet.

## Brytpunkter som gör mer {#breakpoints-that-do-more}

Högerklicka på en brytpunkt för att ändra när den stoppar programmet:

- **Villkorlig**: endast om ett uttryck är sant, till exempel `i == 2`.
- **Antal träffar**: endast när raden har nåtts ett visst antal gånger. Skriv `5`, `>=5` eller `%3` för var tredje gång.
- **Logg**: stoppa inte, utan skriv ett meddelande till utdata.

Panelen **Brytpunkter** visar alla brytpunkter. Där kan du inaktivera en brytpunkt utan att förlora den.

## Granska programmet {#look-at-the-program}

De här panelerna finns på menyn **Visa > Felsök**:

| Panel | Visar |
|---|---|
| **Lokala variabler** | Variablerna i den aktuella metoden |
| **Bevakning** | Uttryck som du anger |
| **Anropsstack** | Anropen som ledde till den aktuella raden; dubbelklicka på ett för att gå till det |
| **Trådar** | Programmets trådar |
| **Konsol** | Utvärderar ett uttryck som du skriver |
| **Inlästa moduler** | Sammansättningarna som har lästs in |

## Välj vad F5 startar {#choose-what-f5-starts}

F5 startar startprojektet, som du anger med **Projekt > Ange som uppstartsprojekt**. Listan i verktygsfältet Felsök innehåller profilerna från projektets `Properties/launchSettings.json`, som anger argument, miljövariabler och URL:er. För ett projekt som har flera plattformar som mål avgör den också vilken som körs.

En mapp som du [öppnar utan en lösning](projects.md#open-a-folder) kan felsökas med dess `.vscode/launch.json`. Jag provade en `node`-konfiguration: knappen **Kör** i verktygsfältet startade programmet med dess `args`, och det stannade vid en brytpunkt. Detta kräver Node.js. Andra konfigurationstyper har inte provats.

## Felsök något som redan körs {#debug-something-that-already-runs}

**Felsök > Anslut till process** ansluter felsökaren till ett .NET-program som körs. **Felsök > Felsök körbar fil** startar ett program som inte ingår i lösningen. Du kan också ansluta medan du redan felsöker ett program.

Välj något av följande för att avsluta felsökningen:

| Kommando | Ett program som du har anslutit till | Ett program som OpenDevelop har startat |
|---|---|---|
| **Felsök > Stoppa process** | Körs vidare | Avslutas |
| **Felsök > Koppla från** | Körs vidare | Körs vidare |

Båda gäller alla program som du felsöker. Ett anslutet program körs också vidare när du stänger OpenDevelop. Jag provade de två kommandona på macOS med konsolappar, inte på Windows eller Linux, och jag provade inte att stänga OpenDevelop.

**Felsök > Återanslut till process** ansluter på nytt till det senaste programmet, även när det har startats om under tiden. Jag provade det med en konsolapp på macOS.

## Felsök flera program {#debug-several-programs}

Felsökaren kan felsöka mer än ett program i taget, till exempel flera [startprojekt](projects.md#the-startup-project), tjänsterna i en [Aspire](aspire.md)-app eller en process som du ansluter till medan du felsöker. När ett program stannar pausas även de andra, och **Fortsätt** kör alla vidare. Om du vill låta de andra köra avmarkerar du **Bryt alla program när ett av dem stannar** i **Verktyg > Inställningar > Felsökning**. Jag har inte provat den här pausen.

Felsökarens paneler, **Fortsätt** och stegkommandona följer ett program. Välj det i listan över processer i verktygsfältet Felsök, eller dubbelklicka på det i fönstret **Processer**. Om ett annat program stannar medan du tittar på ett stoppat program visar utvecklingsmiljön det när du har fortsatt.

**Stoppa** avslutar felsökningen av alla program. De som du har anslutit till körs vidare.

Jag provade två startprojekt och två tjänster i en Aspire-app på macOS med Apple Silicon, med utvecklingsmiljöns automatisering: båda programmen visades i listan, vart och ett kunde väljas och **Stoppa** avslutade dem. Jag anslöt också till ett andra program: **Stoppa** avslutade det startade programmet, och det anslutna kördes vidare. Jag provade inte att ett annat program stannar medan du tittar på ett.

## Stega in i ett paket {#step-into-a-package}

Felsökaren kan öppna källkoden för ett NuGet-paket med SourceLink, när paketet anger var dess källkod finns. Källkoden laddas ned när du stegar in i paketet eller väljer en av dess stackramar. Jag har inte provat detta.

## Felsök kod som saknar källkod {#decompiled-code}

Du kan felsöka ett bibliotek utan dess källkod. OpenDevelop dekompilerar det till C#.

1. Pausa programmet, till exempel vid en brytpunkt.
2. Fönstret **Anropsstack** utelämnar bibliotekens stackramar. Högerklicka i det och välj **Visa extern kod**. Den dekompilerade stackram där programmet stannade finns alltid i listan.
3. Dubbelklicka på en av bibliotekets stackramar. Den dekompilerade filen öppnas vid den instruktion som körs.
4. Sätt brytpunkter i den filen, titta på de lokala variablerna eller stega.

Fliken har ett lås och **[decompiled]** efter namnet, och biblioteket visas i panelen **Projekt**. Du kan läsa koden men inte ändra den. Brytpunkterna nås också när du startar programmet igen. När felsökaren hittar bibliotekets ursprungliga symboler och källkod visar den dem och dekompilerar inte.

Du kan också högerklicka på ett bibliotek i fönstret **Inlästa moduler** och välja **Öppna dekompilerad kod**. Se [Läs en sammansättning utan dess källkod](assemblies.md).

**Stega in** går in i ett biblioteks kod endast när **Använd funktionen "Just My Code" vid stegning** är avstängt i **Verktyg > Inställningar > Felsökning**. Det är på som standard, och då stannar **Stega in** i din egen kod. När alternativet är avstängt stannar felsökaren också i små hjälpfunktioner i .NET; **Stega ut** tar dig tillbaka.

Ett stort bibliotek tar tid första gången det används: .NET:s kärnbibliotek tog 20 till 25 sekunder på min dator och över två minuter på en långsam virtuell dator. Statusfältet visar förloppet, och **Avbryt** stoppar det. Koden är då inte tillgänglig förrän du startar felsökningen igen.

Om ingen kod öppnas:

- **Dekompilera kod utan symboler vid felsökning** kan vara avstängt i **Verktyg > Inställningar > Dekompilator**. Statusfältet visar i så fall det.
- Vissa bibliotek saknar post i felsökningskatalogen, och OpenDevelop kan inte skapa symboler för dem. Panelen **Utdata** visar i så fall det.

Jag provade detta på macOS och Linux, och utvecklarna provade det på Windows, med bibliotek från .NET och Newtonsoft.Json.

## Felsök C# och C++ tillsammans {#native-code}

På Windows x64 kan en felsökningssession omfatta ett C#-program och de C++-bibliotek som det anropar.

1. Bygg C++-biblioteket med felsökningsinformation och behåll dess `.pdb`-fil.
2. Öppna C#-projektets alternativ med **Projekt > Projektalternativ**. Markera **Felsök även maskinkod (C++, på Windows x64)** på sidan **Felsök**. Alternativet är avstängt som standard.
3. Sätt brytpunkter i `.cs`- och `.cpp`-filerna och tryck på F5.

Fönstret **Anropsstack** visar då anropen från båda språken i en lista. De lokala variablerna och parametrarna i C++-funktioner visas med sina strukturer, och **Stega in**, **Stega över** och **Stega ut** går från C# till C++ och tillbaka.

Alternativet är projektets egenskap `EnableUnmanagedDebugging`. Om du vill slå på det för endast en startprofil skriver du detta i `Properties/launchSettings.json`:

```json
{
  "profiles": {
    "With native code": {
      "commandName": "Project",
      "nativeDebugging": true
    }
  }
}
```

Vad det inte gör:

- Det fungerar endast på Windows x64. På andra system felsöks bara C#-koden.
- Det är till för program som du startar med F5, inte för **Anslut till process**.
- Du kan titta på värdena i C++-variabler men inte ändra dem. En bevakning kan endast ange variabler, medlemmar och element, till exempel `a.b->c[1]`.
- En brytpunkt i C++-kod kan inte ha ett villkor.
- Hot Reload är avstängt. Utdata för **Felsök** visar det.
- Programmet avslutas när du stoppar felsökningen. Du kan inte koppla från det.
- C++-kod utan symboler har ingen källkod att stanna i.

C++/CLI-bibliotek, som byggs med `/clr`, behöver inte alternativet: deras hanterade kod felsöks på samma sätt som C#.

Utvecklarna provade detta i utvecklingsmiljön på Windows x64, med en testversion av 6.0.0 och den felsökare som följer med. Jag har inte provat det.

Om du vill öppna och bygga även C++-biblioteket i OpenDevelop, se [C++-projekt](cpp-projects.md).

## Ändra kod medan den körs {#change-code-while-it-runs}

**Felsök > Starta Hot Reload** startar programmet med Hot Reload, om projekttypen stöder det. Redigera koden och välj sedan **Felsök > Tillämpa Hot Reload-ändringar**. Med **Verktyg > Inställningar > Felsökning > Allmänt** kan ändringar tillämpas varje gång du sparar. Hot Reload är avstängt medan du [även felsöker C++-kod](#native-code).

Hot Reload för C# fungerar också efter **Felsök > Anslut till process** om programmet startades med miljövariabeln `DOTNET_MODIFIABLE_ASSEMBLIES=debug` och är bygget i projektets utdatamapp. Jag provade det på macOS med en konsolapp: en ändring som inte hade sparats tillämpades. Det har inte körts på Linux. När programmet inte kan ta emot ändringar, till exempel för att variabeln saknas, innehåller utdata för **Felsök** en rad som börjar med ”No Hot Reload:” och anger orsaken. Information om containrar finns i [Container Manager](extra-addins.md#container-manager).

<a id="new-in-600-rc8"></a><a id="new-in-6-0-0-rc8"></a>

## Fler fönster och kommandon {#more-debugger-windows}

Jag provade den här delen i en testversion av 6.0.0 på macOS med Apple Silicon, med en liten konsolapp och med utvecklingsmiljöns automatisering. Det som jag inte provade anges. Projektets egna tester av de här funktionerna körs på Windows och macOS. På Linux kontrolleras endast grundläggande felsökning.

**Fler fönster.** **Automatiska**, **Parallella stackar**, **Minne**, **Register** och **Disassemblering** är nya. **Snabbövervakning** (Skift+F9) utvärderar ett uttryck och följer det medan du stegar. I fönstret **Trådar** kan du frysa och byta trådar, och flagga dem som du vill hitta igen; jag provade inte flaggor.

- **Uppgifter** visar programmets oavslutade uppgifter: de `async`-metoder som väntar vid en `await` och de uppgifter som en tråd kör. Listan överst i **Parallella stackar** växlar mellan trådar och uppgifter.
- **Parallell bevakning** visar värdena för dina uttryck i varje anrop av den aktuella metoden, på alla trådar.
- **Utforskaren för stackspårning** tar emot en stackspårning som du klistrar in, till exempel från en logg. Dubbelklicka på en rad för att gå till dess kod i den öppna lösningen. En sökväg från en annan dator matchas med filens namn.
- **Levande visuellt träd** och **Utforskaren för levande egenskaper** visar elementen i ett WPF-program som körs och deras egenskaper. Starta programmet med Hot Reload. Med **Välj element** kan du klicka på ett element i programmet för att hitta det i trädet, och du kan ändra ett lokalt värde där. Medan programmet är pausat visar de inget nytt. Jag provade inte dessa två.

  Från 6.0.1 visas två knappar för dem när du pekar på Hot Reload-märket i namnlisten på det program som körs. **Levande visuellt träd** tar fram IDE:n med det fönstret, och **Välj element** startar eller avslutar val av ett element.

Fönstret **Register** innehåller också vektorregistren och kontrollregistren för flyttal: `V0` till `V31` på ARM64 och `XMM0` till `XMM15` på x64. Ett 32-bitars x86-program har inga. De visas endast medan den översta stackramen i anropsstacken är vald. Verktygstipset för ett vektorregister läser det som double-värden, float-värden och heltal. Jag såg `V0` till `V31` på macOS med Apple Silicon; x64 har inte provats.

**Konsolprogram i terminalen.** Ett konsolprogram som du felsöker körs i panelen **Terminal**, där du kan skriva dess indata. Panelen ligger kvar överst medan du felsöker och efter att programmet har avslutats. Om du i stället vill ha utdata i utdata för **Felsök** stänger du av **Kör konsolprogram i Terminal-fönstret, som tar emot deras indata** i **Verktyg > Inställningar > Felsökning**. Om programmet inte kunde startas visas i stället utdata för **Felsök** överst, med orsaken. Jag provade inte ett program som inte kan startas.

På macOS och Linux körs även ett konsolprogram som du startar utan felsökaren (Ctrl+F5, på macOS Alt+F5) i panelen **Terminal**, enligt samma alternativ. I Windows behåller det ett eget konsolfönster. **Stoppa process** (Skift+F5) är inte tillgängligt för ett sådant program: tryck på Ctrl+C på dess flik eller stäng fliken.

**Ändra ett värde.** Ge en lokal variabel ett nytt värde i fönstret **Lokala variabler**. Där kan du också ändra medlemmar och matriselement i ett expanderat värde. Att ändra dem i **Bevakning**, **Snabbövervakning** och verktygstipset har inte provats.

**Hitta ett värde.** **Lokala variabler**, **Automatiska** och **Bevakning** har ett sökfält som letar efter ett namn, ett värde eller en typ, även inuti expanderade värden. Det är dolt tills du vill ha det: tryck på Ctrl+F (Cmd+F på macOS) i panelen, eller högerklicka bredvid raderna och välj **Sök** på menyn. Esc stänger det och visar alla värden igen. **Visa värden hexadecimalt** på snabbmenyn för ett värde ändrar hur alla tal visas.

**Samlingar.** Visualiseraren för en lista eller en matris visar en rad för varje objekt och en kolumn för var och en av dess medlemmar. Du kan filtrera och sortera raderna och exportera dem till en CSV-fil. Jag provade inte detta.

**Brytpunkter som gör mer.** Högerklicka på en brytpunkt för att göra den **Tillfällig**, så att den tas bort när den har stoppat programmet, för att begränsa den till en tråd eller process med **Filter** eller för att låta den **Vänta på** en annan brytpunkt. Ge brytpunkter **Etiketter** för att gruppera dem i fönstret **Brytpunkter**. Kryssrutan för en grupp aktiverar eller inaktiverar alla dess brytpunkter. **Exportera brytpunkter** och **Importera brytpunkter** sparar dem i en fil och läser in dem igen. Jag provade inte **Filter** och **Vänta på**.

**Flytta dig genom programmet.** **Framtvinga körning till markören** går till raden med markören och ignorerar brytpunkter på vägen. **Visa nästa instruktion** går tillbaka till den instruktion som körs härnäst, när du har tittat på annan kod. Verktygsfältet **Felsök** visar trådarna och stackramarna medan programmet är pausat. Jag provade endast det första av dessa tre.

**En andra instans.** **Felsök > Starta ny instans** på snabbmenyn för ett projekt startar det igen vid sidan av de program som du redan felsöker.

**Källgeneratorer.** Ett generator- eller analysatorprojekt med en `DebugRoslynComponent`-startprofil startas med F5, och brytpunkter i det nås. Jag provade inte detta.

**Brytpunkter och stegning.** En funktionsbrytpunkt stannar i en metod utifrån dess namn: **Felsök > Ny funktionsbrytpunkt**. En ögonblicksbildspunkt registrerar variablerna utan att stoppa programmet, i fönstret **Ögonblicksbilder**. **Felsök > Stega in i ett visst anrop** visar anropen på raden, och du väljer det som du vill stega in i. **Run to Click** visar en pil bredvid en rad medan programmet är pausat, och ett klick kör till raden. Alternativet som håller de andra trådarna pausade medan du stegar har inte provats.

**I redigeraren.** Medan programmet är pausat visas variablernas värden i små färgade bubblor efter raderna som använder dem: blågrå för ett värde, orange för ett som har ändrats sedan det senaste stoppet och ljusgröna för den tid som ett steg tog. Ett värde som inte får plats i redigerarens bredd förkortas eller utelämnas, så en bredare redigerare visar mer. Om du vill stänga av värdena avmarkerar du **Visa variablernas värden i slutet av raderna vid felsökning** i **Verktyg > Inställningar > Felsökning**.

PerfTips visar hur lång tid ett steg tog, och ett datatips kan fästas vid sin rad. JSON-strängar har en visualiserare som visar dem som ett träd. Visualiserarna för HTML och bilder har inte provats.

**Undantag.** När ett undantag stoppar programmet visar ett kort under raden dess typ och meddelande, i stället för en dialogruta.

**Bibliotek.** Felsökaren letar efter ett biblioteks ursprungliga symboler i dina symbolmappar och, när du slår på det, på symbolservrar. Den visar den ursprungliga källkoden innan den övergår till [dekompilering](#decompiled-code). Jag provade detta med Newtonsoft.Json. Källkod som är inbäddad i en PDB visas också; det har inte provats.

**Minnesdumpar.** **Felsök > Felsök minnesdump** öppnar en dumpfil så att du kan läsa dess trådar, stackar och variabler. Dumpen måste komma från samma operativsystem och arkitektur som utvecklingsmiljön. Jag öppnade en dump som .NET-körmiljön skrev när ett program kraschade (`DOTNET_DbgEnableMiniDump=1`), och en som jag sparade vid en brytpunkt med **Felsök > Spara dump som**.

**Just My Code.** Alternativet i **Verktyg > Inställningar > Felsökning** är på från början. När alternativet är avstängt går **Stega in** [in i bibliotek](#decompiled-code).

## Om en brytpunkt inte nås {#if-a-breakpoint-is-not-hit}

- Bygg konfigurationen Debug. Release-kod är optimerad, så en rad kanske inte längre finns för sig.
- Bygg igen om koden har ändrats sedan det senaste bygget.
