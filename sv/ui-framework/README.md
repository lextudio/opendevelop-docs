# UI-ramverk

OpenAvalon tar en välbekant WPF-programmeringsmodell till skrivbord, mobiler och webbläsare. OpenDevelop självt använder OpenAvalon för att köra sin WPF-baserade utvecklingsmiljö på Windows, macOS och Linux. OpenAvalon-paketen är förhandsversioner; testa ditt program på varje mål innan du planerar en utgåva.

[Utforska OpenAvalon](/sv/openavalon/) för att se vad det erbjuder på varje plattform.

## Börja här {#start-here}

1. [Ditt första OpenAvalon-program](first-program.md): skapa ett litet program och kör det på ditt system.
2. [Migrera ett WPF- eller Windows Forms-program](migrating.md): ändra ett befintligt projekt steg för steg.
3. [OpenAvalon](openavalon.md): vad det erbjuder, inklusive XAML-kompilering, värdar för mobiler och webbläsare, tillgänglighet och utskrift.
4. [Använd OpenAvalon-paketen](use-openavalon.md): lägg till paketkällan och slå på XAML-källgeneratorn.

## Vad det består av {#what-it-is-made-of}

OpenAvalon kör WPF-program och Windows Forms-program på Windows, macOS och Linux, och WPF-program på iOS, Android och i webbläsaren, i WebAssembly. Ett program kan använda WPF, Windows Forms eller båda. Grafikmotorn under dem ritar med Metal, Vulkan eller Direct3D 12, och i webbläsaren med WebGPU. Normalt väljer du inte delarna själv: `OpenAvalon.Sdk` har med sig dem.

OpenAvalon underhålls av LeXtudio, liksom OpenDevelop. Dess egen kod använder [MIT-licensen](https://github.com/lextudio/openavalon/blob/main/LICENSE); [meddelandena om tredje part](https://github.com/lextudio/openavalon/blob/main/THIRD-PARTY-NOTICES.md) listar de projekt som ingår och deras licenser.

## Varifrån det kommer {#where-it-comes-from}

OpenAvalon samlar koden från tre projekt med öppen källkod av Wiesław Šoltés: LibreWPF, LibreWinForms och ProGPU. De är MIT-licensierade, och vi är tacksamma för dem. LeXtudio tillför eget designarbete och egna patchar, tar in nytt arbete från dessa projekt, erbjuder sina ändringar tillbaka till dem och publicerar paket som passar ihop med varandra.

## Jämfört med Microsofts WPF och Windows Forms {#compared-with-microsofts-wpf-and-windows-forms}

| | Microsoft | OpenAvalon |
|---|---|---|
| System | Windows | Windows, macOS och Linux |
| Läge | Produkt med support | Förhandsversion |
| Del av .NET SDK | Ja | Nej, projektfilen anger paketet `OpenAvalon.Sdk` |
| Utskrift och tillgänglighet | Ja | Varierar mellan distributioner och plattformar; se [OpenAvalon](openavalon.md) |

OpenDevelop fungerar med båda. För ett nytt projekt kan du överväga att börja med `OpenAvalon.Sdk`, även när programmet först är avsett för Windows: det fungerar bäst med OpenDevelop. Projektmallarna ingår, designvyn fungerar på Windows, macOS och Linux, och programmet kan köras på de andra systemen senare. [Ditt första OpenAvalon-program](first-program.md) visar hur du börjar.

Välj Microsofts version om du behöver en produkt med support snarare än en förhandsversion. Designvyn för ett projekt som använder den är bara tillgänglig på Windows.

## Få hjälp {#getting-help}

Frågor, idéer och felrapporter är alla välkomna som [GitHub-ärenden i OpenDevelop](https://github.com/lextudio/OpenDevelop/issues), oavsett om de gäller utvecklingsmiljön eller OpenAvalon. Ta med paketversionen, operativsystemet och arkitekturen samt ett litet program som återskapar problemet.
