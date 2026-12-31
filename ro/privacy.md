# Confidențialitate

Această pagină se referă la site-ul [opendevelop.net](https://opendevelop.net), administrat de LeXtudio Inc. Nu se referă la programul OpenDevelop pe care îl instalați. Ultima modificare la 26 decembrie 2026.

## Google Analytics, numai dacă acceptați {#google-analytics-only-if-you-accept}

Am dori să știm ce pagini sunt citite, ca să le putem îmbunătăți. Site-ul folosește Google Analytics pentru aceasta, prin Google Tag Manager, dar numai după ce alegeți **Accept**. Înainte de aceasta și dacă alegeți **Resping**, browserul nu contactează Google pentru acest site, iar site-ul nu setează cookie-uri.

Dacă acceptați:

- Google primește paginile pe care le deschideți, cât derulați și linkurile și descărcările alese, împreună cu tipul browserului și al dispozitivului, locația aproximativă și adresa IP.
- Browserul stochează cookie-urile `_ga` și `_ga_4NTTFFSEWG` până la doi ani. Ele leagă vizitele aceluiași browser.
- Google poate prelucra datele în Statele Unite și în alte țări. Consultați [cum folosește Google aceste date](https://policies.google.com/technologies/partner-sites).

Vedem statistici, nu numele dumneavoastră.

## Schimbați alegerea {#change-your-choice}

Puteți schimba alegerea oricând: <CookieSettings />. Dacă alegeți **Resping** după ce ați acceptat, site-ul oprește Google Analytics și îi șterge cookie-urile.

Browserul își amintește alegerea în stocarea locală. Ea nu ne este trimisă. Dacă ștergeți datele acestui site din browser, site-ul întreabă din nou.

## Cloudflare {#cloudflare}

Cloudflare livrează acest site. Ca orice server web, primește adresa IP și adresa paginii pe care o cereți. Consultați [politica de confidențialitate Cloudflare](https://www.cloudflare.com/privacypolicy/).

## OpenDevelop în browser {#opendevelop-in-the-browser}

Versiunea web rulează în browser la [ide.opendevelop.net](https://ide.opendevelop.net/). IDE-ul lucrează în browserul dumneavoastră și nu ne trimite codul. Numai când folosiți Git cu GitHub, ce clonați și trimiteți prin push trece prin serverul nostru. Această secțiune se referă numai la acea adresă. Dacă folosiți versiunea web pe [serverul altcuiva](manual/web-server.md), întrebați-i pe cei care îl administrează.

- Fișierele, setările și pachetele pe care le restaurați rămân în acest browser, în stocarea pe care o păstrează pentru acea adresă. Dacă deschideți un folder de pe calculator, OpenDevelop citește și modifică fișierele din el, după ce browserul v-a întrebat.
- Cât timp un document are modificări nesalvate, browserul păstrează o copie a textului lui în aceeași stocare, cu numele soluției și ale fișierelor deschise și poziția cursorului. Copia dispare când salvați sau închideți documentul. Textul care nu a putut fi adus înapoi după o cădere rămâne până când îl ștergeți.
- Cloudflare livrează pagina, ca și acest site.
- Când clonați, faceți pull sau push, browserul trimite cererile Git la ide.opendevelop.net, iar un mic program de acolo, care rulează la Cloudflare, le transmite către GitHub. GitHub nu răspunde direct paginilor altor site-uri. Numele depozitelor, conținutul lor și conectarea dumneavoastră trec prin acel program. Programul însuși nu are cod care să le stocheze sau să le înregistreze. Rulează însă la Cloudflare, care poate păstra jurnale ale cererilor, cu adresa IP și numele depozitelor: consultați [politica de confidențialitate Cloudflare](https://www.cloudflare.com/privacypolicy/). Puteți citi [codul lui](https://github.com/lextudio/opendevelop-web/blob/master/server.js).
- Vă conectați pe pagina proprie a GitHub, cu GitHub App **OpenDevelop Web**, așa că nu primim niciodată parola. GitHub dă paginii o cheie valabilă cel mult opt ore. Ea există numai în memoria paginii și dispare când o închideți sau o reîncărcați. În setările dumneavoastră de la GitHub puteți retrage oricând permisiunea. Consultați [declarația de confidențialitate GitHub](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
- După ce v-ați conectat, browserul primește numele, poza și lista depozitelor direct de la GitHub.
- Fără Git nu aveți nevoie de conectare și nu se întâmplă nimic din acestea.
- Când restaurați sau căutați pachete, browserul contactează nuget.org și orice altă sursă de pachete adăugată de dumneavoastră. Ele primesc adresa IP și numele pachetelor. Consultați [declarația de confidențialitate Microsoft](https://go.microsoft.com/fwlink/?LinkId=521839) pentru nuget.org.
- Un program pe care îl rulați poate contacta el însuși alte servere.
- În versiunea web nu există Google Analytics. Dacă l-ați acceptat pe opendevelop.net, browserul trimite și cele două cookie-uri ale lui la ide.opendevelop.net; noi nu le folosim acolo.

Pentru a șterge totul, ștergeți datele ide.opendevelop.net din browser. Fișierele din folderele de pe calculator rămân.

## Întrebări {#questions}

Deschideți o problemă (issue) în [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues). Problemele sunt publice, așa că nu scrieți date personale în ele.
