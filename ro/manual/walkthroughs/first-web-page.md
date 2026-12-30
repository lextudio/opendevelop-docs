<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Prima dumneavoastră pagină web

Scrieți un mic server web și deschideți pagina lui în browser.

Acesta este ghidul pas cu pas **Prima dumneavoastră pagină web** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creați un proiect web {#create}

Alegeți „ASP.NET Core Empty”, introduceți un nume și creați soluția.

Buton în IDE: **Soluție nouă**

## 2. Scrieți pagina {#write}

Deschideți Program.cs din panoul „Proiecte”. Înlocuiți linia cu app.MapGet cu aceasta:

```csharp
app.MapGet("/", () => Results.Content("<h1>Hello!</h1>", "text/html; charset=utf-8"));
```

## 3. Rulați programul {#run}

Apăsați F5. Serverul web pornește, iar pagina se deschide în browser.

Buton în IDE: **Pornește depanarea**

## 4. Adăugați o a doua adresă {#address}

Opriți programul cu Shift+F5 și adăugați această linie deasupra app.Run:

```csharp
app.MapGet("/time", () => DateTime.Now.ToString());
```

Apăsați din nou F5 și adăugați /time la adresa din browser. De fiecare dată când încărcați pagina, ea arată noua oră. Apoi marcați acest pas ca terminat.

## Mai multe informații {#read-more}

- [Web projects](../../../manual/web-projects.md)
