# AWS Lambda

Suplimentul AWS Lambda arată starea instrumentului din linia de comandă AWS (`aws`), listează funcțiile Lambda și jurnalele lor și implementează un proiect în Lambda. Este un front-end pentru `aws` și pentru `dotnet lambda`: nu îl conține pe niciunul și nu cere și nu stochează niciodată o parolă, o cheie sau un token.

> **Nou și în previzualizare.** Suplimentul face parte din lansarea `v6.0.2` a [opendevelop-addins](https://github.com/lextudio/opendevelop-addins) și funcționează cu OpenDevelop 6.0.0 și mai nou. Instalați-l din **Managerul de suplimente**, după cum descrie [Suplimente adiționale](extra-addins.md).

## Ce vă trebuie mai întâi {#what-you-need-first}

- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), cu autentificare făcută (de exemplu cu `aws sso login`) și cu o regiune implicită. Suplimentul caută `aws` în `PATH` și în folderele de instalare obișnuite.
- Pentru implementare, instrumentul global **Amazon.Lambda.Tools** (`dotnet tool install -g Amazon.Lambda.Tools`), un rol IAM existent pentru funcție și un proiect deschis ca folder de încredere. Lambda este un serviciu taxat, chiar și atunci când utilizarea rămâne în cota gratuită.

## Spuneți OpenDevelop unde se află aws {#tell-opendevelop-where-aws-is}

Dacă `aws` este instalat într-un loc unde suplimentul nu caută, alegeți-l în **Instrumente > Opțiuni > Instrumente > AWS Lambda**. Pagina arată ce găsește căutarea automată. Un fișier pe care îl alegeți este folosit singur: dacă nu există, fereastra spune acest lucru.

## Examinați funcțiile {#look-at-your-functions}

1. Alegeți **Instrumente > AWS Lambda...**. Fereastra arată versiunea `aws`, contul, regiunea și cu ce identitate sunteți autentificat.
2. Dacă nu există identitate, alegeți **Sign In (SSO)...**. Aceasta rulează `aws sso login` în panoul **Terminal**.
3. Lista arată funcțiile Lambda din regiune. Selectați una pentru a-i vedea runtime-ul, starea, memoria și ARN-ul, folosiți **Logs** pentru a afișa ultima oră din jurnalul ei în fereastra **Ieșire** sau **Copy ARN**.

Când `aws` raportează o eroare, cum ar fi o permisiune lipsă, fereastra îi arată mesajul în partea de jos.

## Implementați un proiect {#deploy-a-project}

Selectați un proiect în panoul **Proiecte** și alegeți **Instrumente > Deploy to Lambda...**. Suplimentul cere un nume de funcție, o regiune și **numele** rolului IAM (nu ARN-ul lui), arată comanda exactă `dotnet lambda deploy-function` și contul pe care îl va folosi și o rulează în panoul **Terminal** după ce confirmați. Suplimentul nu creează rolul și nu vede rezultatul: alegeți apoi **Reîmprospătează**.

## Ce s-a încercat {#what-was-tried}

Fereastra, lista de funcții, jurnalele și linia de eroare au fost încercate în OpenDevelop 6.0 pe macOS cu un înlocuitor pentru `aws` care dă răspunsuri fixe. Ieșirea adevăratului `aws` și a `dotnet lambda` **nu** a fost verificată: nu erau instalate pe mașină, așa că analiza urmează documentația AWS. **Deploy to Lambda...** nu a fost rulată pe AWS. Windows și Linux nu au fost încercate.
