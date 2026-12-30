<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Priviți codul fără a avea sursa

Citiți cum funcționează o bibliotecă și intrați în ea cu depanatorul.

Acesta este ghidul pas cu pas **Priviți codul fără a avea sursa** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Creează un program {#create}

Creați un program de consolă și înlocuiți textul din Program.cs (Program.vb) cu aceste linii:

C#:

```csharp
string[] names = ["Ada", "Grace"];
string text = string.Join(", ", names);
Console.WriteLine(text);
```

Visual Basic:

```vb
Module Program
    Sub Main()
        Dim names = {"Ada", "Grace"}
        Dim text = String.Join(", ", names)
        Console.WriteLine(text)
    End Sub
End Module
```

## 2. Deschideți codul unei biblioteci {#open}

Țineți apăsat Ctrl și faceți clic pe Join. OpenDevelop transformă biblioteca .NET compilată înapoi în C# și deschide metoda. Fila are un lacăt: puteți citi acest cod, dar nu îl puteți modifica. Biblioteca este mare, așa că prima dată durează puțin.

Apoi marcați acest pas ca terminat.

## 3. Explorați biblioteca {#browse}

Panoul „Proiecte” arată biblioteca sub forma unui proiect numai pentru citire, cu spațiile ei de nume și tipurile ei. „Mergi la definiție” și „Găsește referințele” funcționează în ea ca în propriul cod. Faceți clic dreapta pe o metodă și alegeți „Afișează IL” pentru a vedea ce rulează calculatorul.

Apoi marcați acest pas ca terminat.

## 4. Permiteți intrarea în biblioteci {#justmycode}

Deschideți „Instrumente > Opțiuni > Depanare” și dezactivați „Folosește funcția „Just My Code” la pas cu pas”. Opțiunea ține depanatorul în propriul cod, așa că activați-o din nou la sfârșit.

Apoi marcați acest pas ca terminat.

## 5. Intrați în bibliotecă {#step}

Faceți clic pe marginea din stânga liniei cu Join pentru a pune un punct de întrerupere și apăsați F5. Când programul se oprește, F11 intră în bibliotecă, iar Shift+F11 iese din ea. Prima intrare într-o bibliotecă poate dura un minut sau mai mult.

## 6. Deschideți orice fișier .NET {#assembly}

Alegeți un .dll, un .exe sau un pachet NuGet. Nu este nevoie de o soluție. „Salvează ca proiect C#”, din meniul contextual, scrie tot codul într-un folder.

Buton în IDE: **Deschide un ansamblu**

## Mai multe informații {#read-more}

- [Read an assembly without its source](../../../manual/assemblies.md)
- [Depanarea](../debugging.md#decompiled-code)
- [Use OpenDevelop as an ILSpy replacement](../../../manual/ilspy.md)
