# Google Cloud

Suplimentul Google Cloud arată starea instrumentului din linia de comandă Google Cloud (`gcloud`), listează serviciile Cloud Run și jurnalele lor și implementează un proiect în Cloud Run. Este un front-end pentru `gcloud`: nu îl conține și nu cere și nu stochează niciodată o parolă sau un token.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## Ce vă trebuie mai întâi {#what-you-need-first}

- [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). Suplimentul caută `gcloud` în `PATH` și în folderele de instalare obișnuite.
- Un proiect Google Cloud cu facturarea activată, pentru a lista sau implementa servicii. Cloud Run este un serviciu taxat, chiar și atunci când utilizarea rămâne în cota gratuită.
- Pentru implementare, **Cloud Run Admin API** activat în acel proiect și un proiect deschis ca folder de încredere.

## Spuneți OpenDevelop unde se află gcloud {#tell-opendevelop-where-gcloud-is}

Dacă `gcloud` este instalat într-un loc unde suplimentul nu caută, alegeți-l în **Instrumente > Opțiuni > Instrumente > Google Cloud**. Pagina arată ce găsește căutarea automată. Lăsați caseta goală pentru a folosi rezultatul. Un fișier pe care îl alegeți este folosit singur: dacă nu există, fereastra Google Cloud spune acest lucru în loc să folosească alt `gcloud`.

## Examinați serviciile {#look-at-your-services}

Cu OpenDevelop 6.0.2 și versiunile anterioare, fereastra poate arăta o indicație veche când o deschideți prima dată. OpenDevelop 6.0.3 corectează acest lucru.

1. Alegeți **Instrumente > Google Cloud...**. Fereastra arată versiunea `gcloud`, contul, proiectul, regiunea și dacă există Application Default Credentials.
2. Dacă nu există un cont, alegeți **Sign In (gcloud)...**. Aceasta rulează `gcloud auth login` în panoul **Terminal**, iar dumneavoastră vă conectați în browser, după cum cere `gcloud`.
3. Lista arată serviciile Cloud Run ale proiectului. Selectați unul pentru a-i vedea URL-ul, starea de pregătire și ultima revizie și folosiți **Logs** pentru a afișa cele mai recente linii din jurnal în fereastra **Ieșire** sau **Copy URL**.

Când `gcloud` raportează o eroare, cum ar fi o permisiune lipsă sau un API care nu este activat, fereastra îi arată mesajul în partea de jos.

## Implementați un proiect {#deploy-a-project}

Selectați un proiect în panoul **Proiecte** și alegeți **Instrumente > Deploy to Cloud Run...**. Suplimentul cere un nume de serviciu și o regiune, arată comanda exactă `gcloud run deploy` și o rulează în panoul **Terminal** după ce confirmați. Răspundeți acolo la întrebările proprii ale `gcloud`, de exemplu dacă permiteți cereri neautentificate. Suplimentul nu vede rezultatul: alegeți apoi **Reîmprospătează** în fereastra Google Cloud.

Există și un șablon de proiect **Cloud Run Web** pentru un API minimal ASP.NET Core care ascultă pe portul furnizat de Cloud Run.

## Ce s-a încercat {#what-was-tried}

Fereastra, lista serviciilor, jurnalele și linia de eroare au fost încercate în OpenDevelop 6.0 pe macOS cu un înlocuitor pentru `gcloud` care dă răspunsuri fixe. Analiza ieșirii reale a `gcloud` 596.0.0 a fost verificată cu un `gcloud` real, conectat la un proiect, iar un serviciu Cloud Run real a fost listat și jurnalele lui citite cu aceleași comenzi. **Deploy to Cloud Run...** nu a fost rulată din IDE pe Google Cloud. Windows și Linux nu au fost încercate.
