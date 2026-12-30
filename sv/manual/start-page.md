# Startsidan och menyn Hjälp

**Startsidan** öppnas när OpenDevelop startar utan en lösning eller fil att öppna. Den visar de lösningar som du har öppnat tidigare. Menyn **Hjälp** innehåller länkarna till projektets webbsidor, uppdateringskontrollen och fönstret Om.

De här delarna har provats med testversioner av 6.0.0 på Windows och på macOS (Apple Silicon).

## Startsidan {#the-start-page}

![Startsidan med fyra nyligen använda lösningar](../../manual/images/start-page.png)

Sidan är en flik i dokumentområdet med följande delar:

- En banderoll med logotypen, produktnamnet, orden **The .NET Workbench** och versionen till höger.
- Rutan **Välj projekt**. Den visar dina senaste lösningar. Varje post visar namnet, datumet för den senaste ändringen och sökvägen. Lösningar som inte längre finns på disken utelämnas.
- Knapparna **Öppna Samling**, **Ny Samling** och **Öppna GitHub-lagringsplats...** under listan. Om du har loggat in på [GitHub](../../manual/github.md) visas ditt namn bredvid dem.
- Avsnittet **Lär dig**. Det visar de första [genomgångarna](walkthroughs.md) som du inte har slutfört, så många som får plats i fönstret. Välj en för att öppna dess steg i panelen **Genomgångar**, eller **Alla genomgångar** för hela listan. **Dölj** tar bort avsnittet. Om du vill få tillbaka det väljer du **Hjälp > Genomgångar** och markerar **Visa på startsidan** längst ned i panelen.
- Längst ned finns upphovsrättsmeddelandet och uppgiften att OpenDevelop är licensierat under MIT-licensen.

### Öppna sidan igen {#open-the-page-again}

Välj **Visa > Visa startsida**. Sidan öppnas vid start endast när inget annat läses in. Enligt programkoden räknas en lösning eller en fil som du anger på kommandoraden som inläst, och då visas ingen startsida; jag provade inte detta. Jag hittade ingen inställning som stänger av sidan.

### Öppna en nyligen använd lösning {#open-a-recent-solution}

Klicka på lösningens namn, eller markera dess post och tryck på Retur. Lösningen öppnas och startsidan stängs av sig själv. Om du inte har angett att du litar på mappen än frågar OpenDevelop först om du [litar på dess upphovsmän](../../manual/workspace-trust.md).

Om du högerklickar på en post öppnas en meny med två kommandon:

- **Öppna den innehållande mappen i Utforskaren** visar lösningens mapp i systemets filhanterare.
- **Ta bort från listan över senaste projekt** tar bort posten från listan. Lösningens filer finns kvar.

### Inte provat {#not-tried}

**Öppna den innehållande mappen i Utforskaren**, sidan efter att du har loggat in på GitHub och sidan på Linux.

## Menyn Hjälp {#the-help-menu}

Menyn har följande poster:

| Post | Vad den gör |
|---|---|
| Kontextuell hjälp (F1) | Nedtonad i testet, där inget var öppet. Inte provat i övrigt. |
| Hjälpämnen (Alt+F1) | Öppnar `https://github.com/lextudio/OpenDevelop/blob/master/README.md` i din webbläsare, enligt menydefinitionen. Jag klickade inte på den. |
| Genomgångar | Öppnar panelen med alla [genomgångar](walkthroughs.md). |
| Webb | En lista med länkar, se nedan. |
| Sök efter uppdateringar… | Letar efter en nyare utgåva. Se [Installation](installation.md#updates). |
| Om… | Öppnar fönstret Om. |

OpenDevelop har ingen egen hjälpvisare: posten **Hjälpämnen** öppnar en webbsida.

### Undermenyn Webb {#the-web-submenu}

Länkarna är OpenDevelop på GitHub, Dokumentation, Nedladdningar, Rapportera ett problem, Bidra, Meddelanden om tredjepartskomponenter och Sponsra OpenDevelop, och sedan projekten som OpenDevelop bygger på: AvalonEdit, AvalonDock, ILSpy, LibreWPF och SharpDbg. Posterna och deras webbadresser kommer från menydefinitionen. Jag öppnade dem inte.

### Fönstret Om {#the-about-window}

**Hjälp > Om…** öppnar **Om OpenDevelop**. Fliken **Om** beskriver vad OpenDevelop är och visar versionen, .NET-versionen, operativsystemet, kulturen, om processen är 32- eller 64-bitars och hur mycket minne som används. Fliken **Versionsinformation** öppnades inte. Under flikarna visas versionen och upphovsrätten. Ange uppgifterna i det här fönstret när du rapporterar ett problem; se [Problemlösning](troubleshooting.md).
