<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Scrieți un API web

Răspundeți cu JSON la cererile altor programe și depanați o cerere.

Acesta este ghidul pas cu pas **Scrieți un API web** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați un API web {#create}

Alegeți „ASP.NET Core Web API”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Adăugați o adresă {#write}

Deschideți Program.cs din panoul „Proiecte” și adăugați această linie deasupra lui app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

Partea dintre acolade este luată din adresă, iar ceea ce returnați devine JSON.

## 3. Încercați API-ul {#run}

Apăsați F5. Panoul „Terminal” arată adresa serverului, de exemplu `http://localhost:5241`. Deschideți-o în browser cu /hello/Ada la sfârșit. Răspunsul conține un salut și ora.

Buton în IDE: **Pornește depanarea**

## 4. Depanați o cerere {#breakpoint}

Lăsați programul să ruleze. Faceți clic pe new în linia dumneavoastră și apăsați F7 pentru a pune acolo un punct de întrerupere. Încărcați din nou adresa în browser: programul se oprește, iar panoul „Variabile locale” arată numele. F5 trimite răspunsul.

## 5. Descrieți API-ul pentru alții {#openapi}

În timp ce programul rulează, deschideți /openapi/v1.json în browser. Acest document listează toate adresele cu parametrii lor, iar alte instrumente îl pot citi. Fișierul care se termină în .http conține cereri de exemplu.

Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [Web projects](../../../manual/web-projects.md)
