<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Depanare avansată

Condiții, puncte de jurnalizare, excepții, fire de execuție, Hot Reload și altele.

Acesta este ghidul pas cu pas **Depanare avansată** din IDE. Acolo, **Asistență > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Pregătiți un program {#prepare}

Creați un program de consolă în C# și înlocuiți textul din Program.cs cu aceste linii:

```csharp
int total = 0;
for (int i = 1; i <= 100; i++)
    total += Square(i);
Console.WriteLine(total);

static int Square(int n)
{
    return n * n;
}
```

## 2. Opriți doar când contează {#condition}

Faceți clic pe marginea din stânga liniei cu total += Square(i) pentru a pune un punct de întrerupere, apoi faceți clic dreapta pe el. Alegeți „Condițional”, introduceți i == 50 și apăsați F5. Programul se oprește doar la a 50-a rundă.

## 3. Examinați și schimbați valorile {#inspect}

Puneți cursorul pe total și apăsați Shift+F9. „Urmărire rapidă” arată valoarea și evaluează și expresii precum total / i. În panoul „Variabile locale” (Vizualizare > Depanare > Variabile locale) puteți da lui i altă valoare; programul continuă cu ea.

## 4. Avansați unde doriți {#step}

F11 intră în Square, Shift+F11 iese din el, F10 trece peste un apel. Faceți clic dreapta pe o linie și alegeți „Rulează până la cursor” pentru a ajunge direct acolo sau „Setează instrucțiunea curentă” pentru a continua de acolo fără a rula liniile dintre ele.

## 5. Scrieți în rezultate în loc să opriți {#log}

Faceți clic dreapta pe punctul de întrerupere, ștergeți condiția, alegeți „Jurnal” și introduceți acest text:

```text
{i}: {total}
```

Apăsați F5. Programul nu se oprește, iar panoul „Jurnal Ieșiri” arată valorile din fiecare rundă.

## 6. Opriți la excepții {#exceptions}

Depanatorul se oprește la o excepție pe care nu o tratează nimeni și arată un card cu tipul și mesajul ei. Pentru a opri și la cele tratate, activați „Oprește la excepțiile tratate” în Unelte > Opțiuni > Depanare. „Alege excepțiile” stabilește care.

## 7. Priviți firele de execuție și activitățile {#threads}

Cât timp un program este în pauză, Vizualizare > Depanare are panouri pentru aceasta: „Stive paralele” desenează apelurile tuturor firelor într-o singură imagine, „Activități” listează lucrul asincron neterminat, iar „Fire de execuție” vă permite să treceți la un fir sau să îl înghețați.

## 8. Schimbați codul în timp ce rulează {#hot-reload}

Opriți programul și înlocuiți liniile de deasupra lui Square cu acestea:

```csharp
while (true)
{
    Console.WriteLine(Square(3));
    Thread.Sleep(1000);
}
```

Apăsați F5. Apoi schimbați n \* n în n + n și alegeți Depanare > Aplică modificările Hot Reload. Programul care rulează afișează noul rezultat.

## 9. Depanați un program care rulează deja {#attach}

Depanare > Atașează la proces se conectează la un program .NET care rulează, iar „Detașează” îl lasă să ruleze mai departe. Depanare > Salvare imagine memorie ca păstrează într-un fișier starea unui program în pauză, pe care „Depanează imaginea de memorie” o deschide mai târziu.

## 10. Mergeți mai departe {#more}

Manualul descrie toate ferestrele și comenzile depanatorului.

[Deschide manualul](../debugging.md)
