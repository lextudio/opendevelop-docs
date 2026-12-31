# Tillägg

Tillägg lägger till funktioner i OpenDevelop, till exempel en designer eller ett språk. OpenDevelop levereras med många. **Tilläggshanteraren** installerar fler, och den kan även uppdatera och ta bort dem.

Öppna den med **Verktyg > Tilläggshanteraren**.

![Tilläggshanteraren](../../manual/images/addin-manager.png)

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Använd en genomgång för att följa stegen i IDE:n: [Publicera ett tillägg](walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Listorna {#the-lists}

Hanteraren har tre listor:

- **Installerade** visar de tillägg som du har installerat. Markera **Visa förinstallerade tillägg** för att även se dem som följer med OpenDevelop.
- **Tillgängliga** visar tillägg som du kan installera.
- **Uppdateringar** visar nyare versioner av de tillägg som du har.

Skriv i rutan **Sök** för att begränsa en lista.

## Installera ett tillägg {#install-an-addin}

Markera ett tillägg i **Tillgängliga** och välj **Installera**. För att installera ett tillägg från en fil väljer du **Installera från arkivfil** och markerar dess `.odaddin`- eller `.addin`-fil. När du öppnar en `.odaddin`-fil med **Arkiv > Öppna > Fil** frågar OpenDevelop också om den ska installeras; det har jag inte provat. En ändring börjar gälla efter att du har startat om OpenDevelop. Ett tillägg stängs av med **Inaktivera** och tas bort med **Avinstallera**.

## Var tilläggen kommer ifrån {#where-addins-come-from}

Hanteraren listar de tillägg som har släppts på GitHub av lagringsplatser som du litar på. OpenDevelop 6.0 litar från början på `lextudio/opendevelop-addins`. Lägg till andra under **Verktyg > Inställningar > Tillägg > Betrodda lagringsplatser**, som `owner/repository`. **Verktyg > Inställningar > Tillägg > Allmänt** har alternativet att söka efter uppdateringar automatiskt.

Ett tillägg körs inuti OpenDevelop med alla dina rättigheter, så det kan göra allt som du kan. Lita bara på lagringsplatser vars författare du känner till.

Ett tillägg som inte stöder ditt system avvisas när du installerar det, med ett meddelande som anger vilka system som stöds.

## Tillägg från lagringsplatsen opendevelop-addins {#addins-from-the-opendevelop-addins-repository}

Lagringsplatsen `lextudio/opendevelop-addins` publicerar de tillägg som inte följer med i OpenDevelop-paketet, såsom en HTTP-klient, en profilerare, kodtäckning, C++-projekt och Workflow Designer. De är mindre stabila och får mindre stöd än de tillägg som följer med OpenDevelop. [Extra tillägg (förhandsversion)](extra-addins.md) listar dem och vad som iakttogs när de provades.

## Skriv egna {#write-your-own}

Se [guiden för utökningsbarhet](../extensibility/README.md).
