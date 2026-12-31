# Privacy

Deze pagina gaat over de website [opendevelop.net](https://opendevelop.net), die door LeXtudio Inc. wordt beheerd. Ze gaat niet over het OpenDevelop-programma dat u installeert. Laatst gewijzigd op 26 december 2026.

## Google Analytics, alleen als u accepteert {#google-analytics-only-if-you-accept}

We willen graag weten welke pagina’s worden gelezen, zodat we ze kunnen verbeteren. De site gebruikt daarvoor Google Analytics, via Google Tag Manager, maar pas nadat u **Accepteren** hebt gekozen. Voor die tijd, en als u **Weigeren** kiest, neemt uw browser voor deze site geen contact op met Google, en zet de site geen cookies.

Als u accepteert:

- Google ontvangt de pagina’s die u opent, hoe ver u scrolt en de koppelingen en downloads die u kiest, met het soort browser en apparaat, uw locatie bij benadering en uw IP-adres.
- Uw browser bewaart de cookies `_ga` en `_ga_4NTTFFSEWG` maximaal twee jaar. Ze herkennen bezoeken van dezelfde browser als bij elkaar horend.
- Google kan de gegevens in de Verenigde Staten en andere landen verwerken. Zie [hoe Google deze gegevens gebruikt](https://policies.google.com/technologies/partner-sites).

We zien statistieken, niet uw naam.

## Uw keuze wijzigen {#change-your-choice}

U kunt uw keuze op elk moment wijzigen: <CookieSettings />. Als u **Weigeren** kiest nadat u had geaccepteerd, stopt de site Google Analytics en verwijdert hij de cookies ervan.

Uw browser onthoudt de keuze in de lokale opslag. Ze wordt niet naar ons verzonden. Als u de gegevens van deze site in uw browser verwijdert, vraagt de site het opnieuw.

## Cloudflare {#cloudflare}

Cloudflare levert deze site. Zoals elke webserver ontvangt het uw IP-adres en het adres van de pagina die u opvraagt. Zie het [privacybeleid van Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop in de browser {#opendevelop-in-the-browser}

De webversie draait in uw browser op [ide.opendevelop.net](https://ide.opendevelop.net/). De IDE werkt in uw browser en stuurt uw code niet naar ons. Alleen wanneer u Git met GitHub gebruikt, gaat wat u kloont en pusht via onze server. Deze sectie gaat alleen over dat adres. Als u de webversie op [de server van iemand anders](manual/web-server.md) gebruikt, vraag het dan aan degenen die hem beheren.

- Uw bestanden, uw instellingen en de pakketten die u herstelt blijven in deze browser, in de opslag die hij voor dat adres bijhoudt. Als u een map van uw computer opent, leest en wijzigt OpenDevelop de bestanden erin, nadat de browser u dat heeft gevraagd.
- Zolang een document wijzigingen heeft die u niet hebt opgeslagen, bewaart de browser een kopie van de tekst in dezelfde opslag, met de namen van de geopende oplossing en bestanden en de plaats van de cursor. De kopie verdwijnt wanneer u het document opslaat of sluit. Tekst die na een crash niet kon worden teruggehaald, blijft staan totdat u haar verwijdert.
- Cloudflare levert de pagina, net als deze site.
- Wanneer u kloont, pullt of pusht, stuurt uw browser de verzoeken van Git naar ide.opendevelop.net, en een klein programma daar, dat bij Cloudflare draait, geeft ze door aan GitHub. GitHub geeft geen rechtstreeks antwoord aan pagina’s van andere sites. De namen van de opslagplaatsen, de inhoud ervan en uw aanmelding gaan door dat programma. Het programma zelf heeft geen code die ze opslaat of logt. Het draait echter bij Cloudflare, dat logboeken van de verzoeken kan bijhouden, met uw IP-adres en de namen van de opslagplaatsen: zie het [privacybeleid van Cloudflare](https://www.cloudflare.com/privacypolicy/). U kunt [de code ervan](https://github.com/lextudio/opendevelop-web/blob/master/server.js) lezen.
- U meldt zich aan op de eigen pagina van GitHub, met de GitHub App **OpenDevelop Web**, dus wij krijgen uw wachtwoord nooit. GitHub geeft de pagina een sleutel voor hoogstens acht uur. Die bestaat alleen in het geheugen van de pagina en is weg wanneer u haar sluit of herlaadt. In uw instellingen bij GitHub kunt u de toestemming op elk moment intrekken. Zie de [privacyverklaring van GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- Nadat u zich hebt aangemeld, haalt uw browser uw naam, uw foto en de lijst met uw opslagplaatsen rechtstreeks bij GitHub op.
- Zonder Git hebt u geen aanmelding nodig, en gebeurt niets van dit alles.
- Wanneer u pakketten herstelt of zoekt, neemt uw browser contact op met nuget.org en met elke andere pakketbron die u hebt toegevoegd. Die ontvangen uw IP-adres en de namen van de pakketten. Zie de [privacyverklaring van Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) voor nuget.org.
- Een programma dat u uitvoert, kan zelf contact opnemen met andere servers.
- Er is geen Google Analytics in de webversie. Als u het op opendevelop.net hebt geaccepteerd, stuurt uw browser ook de twee cookies ervan naar ide.opendevelop.net; wij gebruiken ze daar niet.

Verwijder de gegevens van ide.opendevelop.net in uw browser om alles te verwijderen. Bestanden in mappen van uw computer blijven bestaan.

## Vragen {#questions}

Open een issue in [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Issues zijn openbaar, dus schrijf er geen persoonsgegevens in.
