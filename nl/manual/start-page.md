# Startpagina en het menu Help

De **Startpagina** wordt geopend wanneer OpenDevelop start zonder een oplossing of bestand om te openen. Deze toont de oplossingen die u eerder hebt geopend. Het menu **Help** bevat de koppelingen naar de webpagina’s van het project, de controle op updates en het infovenster.

Deze onderdelen zijn geprobeerd met testversies van 6.0.0 op Windows en op macOS (Apple silicon).

## De startpagina {#the-start-page}

![De startpagina met vier recente oplossingen](../../manual/images/start-page.png)

De pagina is een tabblad in het documentgebied met deze onderdelen:

- Een banner met het logo, de productnaam, de woorden **The .NET Workbench** en rechts de versie.
- Het vak **Project selecteren**. Dit bevat uw recente oplossingen. Elke vermelding toont de naam, de datum van de laatste wijziging en het pad. Oplossingen die niet meer op de schijf staan, worden weggelaten.
- De knoppen **Oplossing openen**, **Nieuwe Oplossing** en **GitHub-opslagplaats openen...** onder de lijst. Als u zich bij [GitHub](../../manual/github.md) hebt aangemeld, staat uw naam ernaast.
- De sectie **Leren**. Deze toont de eerste [rondleidingen](walkthroughs.md) die u nog niet hebt voltooid, zoveel als er in het venster passen. Kies er een om de stappen ervan in het venster **Rondleidingen** te openen, of **Alle rondleidingen** voor de hele lijst. **Verbergen** verwijdert de sectie. Wilt u deze terug, kies dan **Help > Rondleidingen** en schakel **Op de startpagina weergeven** onder in het venster in.
- Onderaan de copyrightvermelding en de mededeling dat OpenDevelop onder de MIT-licentie valt.

### De pagina opnieuw openen {#open-the-page-again}

Kies **Weergave > Toon startpagina**. De pagina wordt bij het opstarten alleen geopend wanneer er niets anders is geladen. Volgens de programmacode geldt een oplossing of een bestand dat u op de opdrachtregel doorgeeft als geladen, en dan is er geen startpagina; ik heb dit niet geprobeerd. Ik heb geen instelling gevonden die de pagina uitschakelt.

### Een recente oplossing openen {#open-a-recent-solution}

Klik op de naam van de oplossing, of selecteer de vermelding en druk op Enter. De oplossing wordt geopend en de startpagina wordt vanzelf gesloten. Als u de map nog niet hebt vertrouwd, vraagt OpenDevelop eerst of u [de auteurs ervan vertrouwt](../../manual/workspace-trust.md).

Als u met de rechtermuisknop op een vermelding klikt, wordt een menu met twee opdrachten geopend:

- **Open de document bevattende map in de Explorer** toont de map van de oplossing in het bestandsbeheer van uw systeem.
- **Verwijder van de lijst met recente projecten** haalt de vermelding uit de lijst. De bestanden van de oplossing blijven bestaan.

### Niet geprobeerd {#not-tried}

**Open de document bevattende map in de Explorer**, de pagina nadat u zich bij GitHub hebt aangemeld, en de pagina op Linux.

## Het menu Help {#the-help-menu}

Het menu bevat deze items:

| Item | Wat het doet |
|---|---|
| Contexthelp (F1) | Grijs weergegeven in de test, waarin niets was geopend. Verder niet geprobeerd. |
| Help-onderwerpen (Alt+F1) | Opent `https://github.com/lextudio/OpenDevelop/blob/master/README.md` in uw browser, volgens de menudefinitie. Ik heb er niet op geklikt. |
| Rondleidingen | Opent het venster met alle [rondleidingen](walkthroughs.md). |
| Web | Een lijst met koppelingen, zie hieronder. |
| Controleren op updates… | Zoekt naar een nieuwere release. Zie [Installatie](installation.md#updates). |
| Info… | Opent het infovenster. |

OpenDevelop heeft geen eigen helpviewer: het item **Help-onderwerpen** opent een webpagina.

### Het submenu Web {#the-web-submenu}

De koppelingen zijn OpenDevelop op GitHub, Documentatie, Downloads, Een probleem melden, Bijdragen, Kennisgevingen van derden en OpenDevelop sponsoren, en daarna de projecten waarop OpenDevelop voortbouwt: AvalonEdit, AvalonDock, ILSpy, LibreWPF en SharpDbg. De items en hun webadressen komen uit de menudefinitie. Ik heb ze niet geopend.

### Het infovenster {#the-about-window}

**Help > Info…** opent **Info over OpenDevelop**. Het tabblad **Info** beschrijft wat OpenDevelop is en vermeldt de versie, de .NET-versie, het besturingssysteem, de cultuur, of het proces 32-bits of 64-bits is, en het gebruikte geheugen. Het tabblad **Versie-informatie** is niet geopend. Onder de tabbladen staan de versie en het copyright. Vermeld de gegevens uit dit venster wanneer u een probleem meldt; zie [Probleemoplossing](troubleshooting.md).
