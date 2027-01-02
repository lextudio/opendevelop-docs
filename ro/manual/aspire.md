# Aspire

[Aspire](https://aspire.dev/) pornește un set de servicii dintr-un singur proiect C#, **AppHost**. Suplimentul Aspire creează astfel de aplicații și le rulează din OpenDevelop, cu propriul instrument din linia de comandă `aspire`.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## Ce vă trebuie {#what-you-need}

- **Aspire CLI**. Consultați [cum se instalează](https://aspire.dev/get-started/install-cli/). Am folosit versiunea 17.0.2.
- SDK-ul .NET.
- Docker sau Podman numai pentru resursele care rulează în containere, cum ar fi un cache Redis.

OpenDevelop caută `aspire` în calea din **Instrumente > Opțiuni > Instrumente > Aspire**, apoi în variabila `OD_ASPIRE`, apoi în `PATH` și în folderele de instalare obișnuite. CLI folosește SDK-ul .NET pe care l-ați ales în **Instrumente > Opțiuni > .NET SDK**. Într-un folder în care nu aveți încredere, **Add Aspire Support**, **Run** și **Add an Integration** nu rulează.

## Începeți cu Aspire {#start-with-aspire}

**O aplicație nouă.** Alegeți **Fișier > New Aspire App...** sau același buton din fereastra Aspire. Dați un folder și un nume. OpenDevelop creează soluția de pornire Aspire (un AppHost, setări implicite de serviciu, un front-end web și un API), o deschide și face AppHost proiectul de pornire. Prima dată descarcă și șabloanele.

**O soluție existentă.** Alegeți **Add Aspire Support...** în meniul contextual al soluției sau al unui proiect web și selectați proiectele pe care le pornește Aspire. Un nou proiect AppHost este adăugat la soluție și devine proiectul de pornire. Dacă soluția are deja un AppHost, proiectele sunt adăugate la el. Proiectele de servicii nu sunt modificate. Pentru a conecta un serviciu la altul, folosiți dumneavoastră `WithReference` în sursa AppHost.

## Rulați cu F5 {#run-with-f5}

Cu AppHost ca proiect de pornire, **F5** pornește AppHost și serviciile lui .NET din IDE, fără comanda `aspire`. Containerele și alte programe sunt în continuare pornite de Aspire.

- Depanatorul se atașează la fiecare serviciu care are un punct de întrerupere sau folosește o bibliotecă ce are unul, de la pornirea programului. Depanează AppHost dacă AppHost are un punct de întrerupere. Fără niciun punct de întrerupere, nu se depanează nimic, iar fereastra Aspire spune acest lucru.
- Pentru a depana un singur proiect, faceți clic dreapta pe el în fereastra Aspire și alegeți **Debug This Project on F5**.
- Când se depanează mai multe programe, consultați [Depanați mai multe programe](debugging.md#debug-several-programs).
- **Ctrl+F5** rulează totul fără depanator. **Shift+F5** oprește AppHost și fiecare serviciu.
- Un serviciu aflat în afara soluției sau un singur fișier C# rulează, dar nu este depanat.
- Browserul nu se deschide singur. Folosiți **Open the Aspire Dashboard** din fereastra Aspire.
- Ieșirea AppHost este în panoul Ieșire, categoria **Aspire**. Dacă depanați AppHost, o are și ieșirea Depanare, împreună cu token-ul de autentificare al tabloului de bord. Eliminați token-ul înainte de a partaja acea ieșire.

## Fereastra Aspire {#the-aspire-window}

Deschideți-o cu **Instrumente > Aspire...**. Linia de sub bara de instrumente arată versiunea CLI, AppHost și dacă rulează.

| Buton sau element de meniu | Ce face |
|---|---|
| **Run** | Rulează `aspire run` în Terminal. Lista arată apoi resursele cu starea, sănătatea și punctele lor de acces. |
| **Stop** | Oprește AppHost și resursele lui. |
| **Attach the Debugger** | Se atașează la proiectul .NET selectat. Punctele de întrerupere funcționează de atunci, nu de la pornirea programului. |
| **Follow the Selected Resource's Logs** | Deschide o filă Terminal cu jurnalele. |
| **Add an Integration** | Rulează `aspire add` în Terminal. |
| **Check Environment** | Rulează `aspire doctor` și arată rezultatul într-un mesaj. |
| **Open the Aspire Dashboard** | Deschide tabloul de bord în browser. |

Meniul contextual al unei resurse o poate și deschide în browser și o poate porni, opri, reporni sau recompila.

## Certificatul de dezvoltare HTTPS {#the-https-development-certificate}

**Run** nu schimbă niciodată ce consideră calculatorul dumneavoastră de încredere. Dacă Terminalul spune că certificatul de dezvoltare HTTPS nu este de încredere și doriți să îi acordați încredere, rulați chiar dumneavoastră comanda aceasta. Sistemul vă cere parola.

```bash
aspire certs trust
```

## Secrete {#secrets}

Comanda `aspire describe` afișează întregul mediu al fiecărei resurse, inclusiv secretele. Citiți-i ieșirea înainte de a o copia într-un raport de eroare.

## Ce s-a încercat {#what-was-tried}

Pe macOS cu Apple silicon, o versiune de test 6.0.0 și Aspire CLI 17.0.2, fără un runtime de containere, prin automatizarea IDE-ului. Verificările sunt în `tests/check-aspire.py`.

- **Add Aspire Support** pe o soluție cu două proiecte web, **Run**, atașarea depanatorului și oprirea la un punct de întrerupere, precum și **Stop**.
- **Fișier > New Aspire App**, rulat ca o comandă, fără clic cu mouse-ul.
- **Follow Logs** și **Add an Integration** și-au deschis filele Terminal. Nu am citit jurnalele și nu am adăugat nicio integrare.

Cu o versiune de test ulterioară, s-a încercat și F5 cu un punct de întrerupere în fiecare dintre două servicii: ambele au fost depanate și s-au oprit la linia lor, iar **Stop** le-a încheiat. Restul din [Rulați cu F5](#run-with-f5) nu a fost încercat.

Neîncercate: butonul pentru o aplicație nouă, meniul unui singur proiect, butoanele pentru tabloul de bord și punctele de acces, rezultatul **Check Environment**, pornirea și oprirea resurselor individuale, pagina de opțiuni, resursele în containere, Windows și Linux.
