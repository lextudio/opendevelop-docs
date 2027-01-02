# Azure Functions

Suplimentul Azure Functions creează proiecte Azure Functions cu Azure Functions Core Tools (`func`), adaugă funcții, le rulează pe calculatorul dumneavoastră și pornește emulatorul de stocare Azurite. Totul rulează local: nu aveți nevoie de un cont Azure și nimic nu este implementat în Azure.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## Ce vă trebuie mai întâi {#what-you-need-first}

- [Azure Functions Core Tools](https://learn.microsoft.com/azure/azure-functions/functions-run-local), versiunea 4. Suplimentul creează proiecte pentru modelul worker izolat cu .NET 8, .NET 9 sau .NET 10.
- Un [SDK .NET](dotnet-sdks.md) pentru framework-ul ales.
- Pentru a rula funcțiile timer, queue și blob, care au nevoie de o conexiune de stocare, [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), de exemplu din `npm install -g azurite`. Funcțiile HTTP nu au nevoie de el.

## Spuneți OpenDevelop unde sunt instrumentele {#tell-opendevelop-where-the-tools-are}

Dacă `func` sau Azurite sunt instalate într-un loc unde suplimentul nu caută, alegeți-le în **Instrumente > Opțiuni > Instrumente > Azure Functions**. Fiecare casetă arată ce găsește căutarea automată; lăsați-o goală pentru a folosi rezultatul. Un fișier pe care îl alegeți este folosit singur: dacă nu există, fereastra Azure Functions spune acest lucru.

## Creați un proiect {#create-a-project}

1. Alegeți **Instrumente > Azure Functions...**. Linia de stare arată care dintre `func`, SDK-ul .NET și Azurite au fost găsite.
2. Alegeți **New Project...** și completați formularul: folderul în care se creează proiectul (**Răsfoiește...** îl alege), numele proiectului, framework-ul țintă (`net8.0`, `net9.0` sau `net10.0`) și șablonul de declanșator al primei funcții. Alegeți **OK**.
3. Așteptați. Un `func init` și un `func new` reale au durat fiecare aproximativ 30 de secunde pe un Mac cu Apple silicon. Linia din partea de jos a ferestrei spune „Created” cu folderul proiectului când este gata.
4. Deschideți noul `.csproj` cu **Fișier > Deschide > Soluție**.

**New Function...** adaugă o funcție la proiectul soluției deschise care are un `host.json`.

## Rulați-l {#run-it}

Alegeți **Run (func start)**. Pornește `func start` în panoul **Terminal**, în folderul proiectului, și are nevoie de un folder de încredere. Terminalul listează funcțiile și adresele lor; o funcție HTTP răspunde la `http://localhost:7071/api/<name>`.

**Start Azurite** rulează Azurite în terminal, cu datele în folderul local de date al aplicațiilor OpenDevelop. **Use Azurite Storage** setează `AzureWebJobsStorage` la `UseDevelopmentStorage=true` în `local.settings.json` al proiectului. Un proiect creat de `func init` are deja acea valoare, deci aceasta este pentru proiectele care indică altceva.

## Ce s-a încercat {#what-was-tried}

Tot traseul a fost parcurs în OpenDevelop 6.0 pe macOS cu Core Tools 4.17.0 și SDK-ul .NET 11, de un test care conduce IDE-ul: **New Project...** a creat un proiect .NET 10 cu o funcție HTTP, proiectul a fost deschis, **New Function...** a adăugat o funcție timer, **Use Azurite Storage** a păstrat setarea, iar **Run (func start)** a pornit proiectul în terminal, unde a răspuns la `http://localhost:7071/api/Function1` cu „Welcome to Azure Functions!”. A durat aproximativ trei minute și jumătate. A doua rulare, cu Azurite, a creat un proiect cu o funcție timer, a pornit Azurite cu **Start Azurite** și a rulat proiectul; gazda a raportat că rulează. A treia rulare a creat un proiect cu o funcție de coadă, a pus un mesaj în coada ei, a rulat proiectul, iar funcția a luat mesajul din coadă. Fără Azurite, același tip de proiect se oprește la pornire cu „Connection refused” pe portul 10000. Celelalte șabloane au fost încercate numai manual, în afara IDE-ului, iar Windows și Linux nu au fost încercate.
