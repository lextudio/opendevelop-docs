# Proiecte web

OpenDevelop creează, compilează și rulează tipurile de proiecte ASP.NET Core ale SDK-ului .NET. Această pagină arată ce vă oferă fiecare și cum se rulează. Pașii sunt aceiași pentru toate, așa că vin primii.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Prima dumneavoastră pagină web](walkthroughs/first-web-page.md), [Scrieți o aplicație web cu Blazor](walkthroughs/first-blazor-app.md), [Scrieți un API web](walkthroughs/first-web-api.md).
<!-- /walkthroughs -->

## Creați, rulați și opriți {#create-run-and-stop}

1. Alegeți **Fișier > Nou > Soluție**, căutați șablonul (consultați [Tipuri de proiecte și limbaje](templates.md)), introduceți un nume, verificați locația și alegeți **Creează**.
2. Verificați porturile din `Properties/launchSettings.json`. Consultați [Setați porturile](#set-the-ports).
3. Alegeți **Compilare > Compilează soluția**.
4. Alegeți **Depanare > Rulează fără depanator**. Aplicația pornește cu `dotnet`. Serverul afișează adresa pe care ascultă, de exemplu `Now listening on: http://localhost:5101`. Unde apare acel text în IDE nu a fost verificat pentru această pagină.
5. Deschideți acea adresă într-un browser. Dacă profilul de lansare din `launchSettings.json` are `"launchBrowser": true`, pagina se deschide singură de îndată ce serverul răspunde. **Depanare > Rulează** face la fel. Dezvoltatorii OpenDevelop au testat acest lucru; eu nu l-am încercat. Browserul se deschide și când programul nu scrie nimic în timp ce pornește. Pentru ca serverul să ruleze mai întâi pagina de pornire, astfel încât un punct de întrerupere de acolo să oprească înainte de deschiderea browserului, selectați **Solicită pagina de pornire înainte de deschiderea browserului** pe pagina **Lansare ASP.NET Core** a opțiunilor proiectului. Este dezactivată implicit.

Pentru a vă opri la un punct de întrerupere, porniți în schimb cu **Depanare > Rulează**. Consultați [Depanați o aplicație web](#debug-a-web-app).

## Setați porturile {#set-the-ports}

`Properties/launchSettings.json` conține adresele pe care ascultă aplicația, câte o listă pentru fiecare profil (`http` și `https`). În versiunea folosită pentru această pagină, un proiect creat în OpenDevelop poate primi portul `0` în fiecare adresă:

```json
"applicationUrl": "http://localhost:0"
```

Aplicația se oprește atunci la pornire cu mesajul „Dynamic port binding is not supported when binding to localhost”. S-a văzut cu **ASP.NET Core Web API**. Uitați-vă în fișier în orice proiect web pe care îl creați și înlocuiți un `0` cu un număr fix, de exemplu:

```json
"applicationUrl": "http://localhost:5100"
```

În profilul `https`, valoarea are două adrese, de exemplu `"https://localhost:7100;http://localhost:5100"`. Salvați fișierul înainte de a rula proiectul. Celelalte proiecte din această pagină au fost rulate cu porturi setate astfel la numere fixe.

## Tipurile de proiecte {#the-project-types}

| Șablon | Ce obțineți | Rulați-l, apoi |
|---|---|---|
| **ASP.NET Core Empty** | `Program.cs` care răspunde la orice cerere cu un text | `GET /` întoarce `Hello World!` |
| **ASP.NET Core Web API** | `Program.cs` cu un punct final `/weatherforecast`, un fișier `.http`, un document OpenAPI | `GET /weatherforecast` întoarce JSON |
| **ASP.NET Core Web App (Razor Pages)** | `Pages/` cu pagini `.cshtml` și clasele lor `.cshtml.cs` | `GET /` întoarce pagina Home |
| **ASP.NET Core Web App (Model-View-Controller)** | `Controllers/`, `Models/` și `Views/` | `GET /` întoarce pagina Home |
| **Blazor Web App** | `Components/` cu `App.razor`, un layout și pagini precum `Counter.razor` | `GET /` întoarce pagina aplicației |
| **Blazor WebAssembly Standalone App** | `App.razor`, `Layout/`, `Pages/`; rulează în browser | `GET /` întoarce pagina care încarcă aplicația |
| **ASP.NET Core gRPC Service** | `Protos/greet.proto` și `Services/GreeterService.cs` | răspunde clienților gRPC |
| **Worker Service** | `Program.cs` și `Worker.cs`; fără pagină web | scrie o linie în jurnal în fiecare secundă |

Fiecare dintre ele se compilează și pornește din OpenDevelop. Urmează o secțiune pentru fiecare, apoi funcțiile comune tuturor.

### Web API {#web-api}

`Program.cs` mapează `GET /weatherforecast`, care întoarce o listă de cinci prognoze ca JSON. În mediul Development, șablonul oferă și un document OpenAPI la `/openapi/v1.json`. Proiectul are un fișier `.http` cu o cerere de exemplu.

### Razor Pages și MVC {#razor-pages-and-mvc}

Ambele produc pagini pe server. Un proiect Razor Pages păstrează fiecare pagină ca fișier `.cshtml` cu o clasă `.cshtml.cs` alături și un layout comun în `Pages/Shared`. Un proiect MVC are `HomeController` în `Controllers/` și câte o vizualizare pentru fiecare acțiune în `Views/Home`.

### Blazor {#blazor}

O **Blazor Web App** își redă componentele, cum ar fi `Counter.razor`, pe server. O **Blazor WebAssembly Standalone App** nu are cod de server propriu: browserul descarcă runtime-ul .NET și rulează componentele. În ambele, o componentă este un fișier `.razor` cu marcaj și un bloc `@code`. Editorul tratează fișierele `.razor` ca Razor, iar fișierele `.razor.css` ca CSS.

### gRPC {#grpc}

Serviciul este descris în `Protos/greet.proto`, iar `Services/GreeterService.cs` îl implementează. O cerere simplă de la un browser la adresa serviciului primește răspunsul `400 Bad Request`, deoarece adresa vorbește gRPC, nu HTTP obișnuit. Folosiți un client gRPC pentru a-l apela. Niciun client nu a fost încercat pentru această pagină.

### Worker Service {#worker-service}

Un worker service este un program care rulează în fundal și nu are pagină web. `Worker.cs` conține o buclă care scrie ora în jurnal o dată pe secundă, iar `Program.cs` o pornește. Rulați-l cu **Depanare > Rulează fără depanator**; liniile de jurnal apar în ieșirea de consolă a programului.

Fereastra Proiect Nou poate lista două șabloane cu numele **Worker Service**. Unul provine din pachetul de șabloane Microsoft identity, dacă acel pachet este instalat în SDK-ul .NET, și este un proiect mai vechi și diferit. Selectați intrarea al cărei nume scurt este `worker`; fereastra arată numele scurt sub descrierea șablonului.

## Depanați o aplicație web {#debug-a-web-app}

Puneți un punct de întrerupere în codul care tratează o cerere, de exemplu pe o linie din handler-ul `/weatherforecast` al unui proiect Web API, și alegeți **Depanare > Rulează**. Când aplicația este pornită, trimiteți o cerere dintr-un browser sau din fișierul `.http`. Depanatorul se oprește pe linie, iar panoul **Variabile locale** arată variabilele handler-ului. Într-un proiect Web API încercat, panoul a listat `index` și `summaries`. Continuați cu comenzile descrise în [Depanarea](debugging.md).

Codul propriu al paginii se depanează în Chrome, Edge sau Chromium. Arc nu este acceptat. Pentru a folosi alt browser Chromium, setați variabila `CHROME_PATH` la programul lui înainte de a porni OpenDevelop. Nu am încercat acest lucru.

Browserul pornește cu un profil nou și gol, așa că nu sunteți conectat la niciun site în el. Edge se deschide ca invitat, deoarece altfel se conectează cu contul de lucru Windows și vă sincronizează datele. OpenDevelop șterge profilul când se încheie depanarea. Am citit acest lucru în cod și nu l-am încercat.

## Depanarea în Firefox {#debug-in-firefox}

Suplimentul **Depanatorul Firefox**, din [Suplimente adiționale](extra-addins.md), depanează o pagină în Firefox și în browserele bazate pe el. Necesită [Node.js](https://nodejs.org/). Este pentru un dosar pe care l-ați deschis, cu fișierul său `.vscode/launch.json`. Adăugați o configurație cu `"type": "firefox"` și `"request": "launch"`, cu `"file"` pentru o pagină de pe disc sau cu `"url"` și `"webRoot"` pentru o pagină de pe un server. Apoi alegeți **Depanare > Rulează**. O configurație `attach` nu este acceptată. Un punct de întrerupere din codul care rulează în timp ce pagina se încarcă poate fi ratat prima dată. Reîncărcați pagina.

Pe Ubuntu, Firefox este un snap și nu poate citi profilul temporar. Depanarea se termină atunci cu „connect ECONNREFUSED”, iar Firefox rămâne deschis. Setați `"tmpDir"` din configurație la un dosar din spațiul de lucru.

Dezvoltatorii au depanat o pagină cu o compilare anterioară pe macOS cu Zen. Eu nu am încercat.

## Editarea fișierelor unui proiect web {#editing-the-files-of-a-web-project}

Editorul colorează fișierele `.razor` ca Razor, fișierele `.razor.css` ca CSS și fișierele `.cs` ca C#. Completarea codului în fișierele `.razor` și `.cshtml` și Hot Reload pentru o aplicație web care rulează nu au fost încercate pentru această pagină.

## Publicare {#publish}

În panoul **Proiecte**, faceți clic dreapta pe proiectul web și alegeți **Publică în folder**. Comanda există pentru proiectele ASP.NET Core. Alte programe au în schimb [**Publică**](publishing.md). Conform codului din spatele ei, cere un profil, o configurație și un folder de ieșire (implicit `bin/Release/publish`), rulează `dotnet publish` și deschide folderul când reușește. Poate citi profiluri `.pubxml`. Nu s-a rulat o publicare pentru această pagină. Pentru alte ținte, cum ar fi containere sau servicii cloud, rulați `dotnet publish` cu opțiunile necesare țintei în [Terminal](terminal.md).

## Neacoperite {#not-covered}

Alte șabloane web din fereastra Proiect Nou, de exemplu cele cu Microsoft identity, Angular sau React, nu au fost rulate pentru această pagină.
