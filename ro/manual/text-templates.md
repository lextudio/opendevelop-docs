# Șabloane text (T4)

Un șablon T4 este un fișier cu extensia `.tt` care scrie alt fișier: o clasă, o listă de constante, un fișier text. Suplimentul **Text Templating** rulează astfel de șabloane în OpenDevelop. Rulați toate șabloanele soluției cu **Instrumente > Procesează șabloanele T4**

Acești pași au fost încercați pe macOS (Apple silicon) cu un proiect Console App într-o versiune de test 6.0.0. Nu am încercat 5.9.8.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Generați cod cu un șablon](walkthroughs/text-templates.md).
<!-- /walkthroughs -->

## Configurați un șablon {#set-up-a-template}

Comanda rulează numai șabloanele al căror element de proiect numește un generator. Pentru a obține un astfel de șablon, faceți clic dreapta pe proiect în panoul **Proiecte**, alegeți **Adaugă > Element nou** și selectați **Text Template (.tt)**. OpenDevelop scrie apoi generatorul în fișierul de proiect. Conform codului programului, **Adaugă > Fișier nou** nu o face. Nu am încercat niciuna.

Am scris liniile eu însumi, așa cum le scrie Visual Studio:

```xml
<ItemGroup>
  <None Update="Hello.tt">
    <Generator>TextTemplatingFileGenerator</Generator>
    <LastGenOutput>Hello.txt</LastGenOutput>
  </None>
</ItemGroup>
```

Fără elementul `Generator` comanda sare peste șablon, iar panoul **Ieșire** spune că acesta nu are un instrument personalizat. Generatoarele sunt `TextTemplatingFileGenerator`, care rulează șablonul, și `TextTemplatingFilePreprocessor`, care scrie o clasă (vedeți mai jos).

În test, fișierele `.tt` și `.ttinclude` nu erau listate în panoul Proiecte, așa că deschideți-le cu **Fișier > Deschide**.

Începând cu 6.0.1, `$(TargetDir)` și `$(TargetPath)` dintr-un șablon indică spre rezultatul compilării proiectului.

## Rulați un șablon {#run-a-template}

Șablonul `Hello.tt` era:

```
<#@ template language="C#" #>
<#@ output extension=".txt" #>
<# for (int i = 1; i <= 3; i++) { #>
Line <#= i #>
<# } #>
```

Am compilat proiectul o dată, apoi am ales **Instrumente > Procesează șabloanele T4** Fișierul `Hello.txt` a apărut lângă șablon cu liniile `Line 1`, `Line 2` și `Line 3`. Textul de jurnal pe care OpenDevelop îl scrie în consola lui nu avea nicio eroare. Fișierul de ieșire începe cu un marcaj de ordine a octeților.

Observații din test:

- Fișierul de ieșire ia extensia din directiva `output`. Un șablon fără acea directivă a scris un fișier `.cs`, extensia fișierelor de cod ale proiectului C#.
- Când șablonul a scris un fișier `.cs`, OpenDevelop l-a adăugat la fișierul de proiect ca element `Compile` cu `DependentUpon` pe șablon și `AutoGen` setat la `True`, iar fișierul a apărut în panoul Proiecte.
- Un fișier `.ttinclude` a fost citit cu `<#@ include file="Common.ttinclude" #>`, iar un bloc de funcție de clasă (`<#+ ... #>`) din el a funcționat: o valoare din fișierul inclus a apărut în ieșire.
- Textul `$(ProjectName)` din corpul șablonului a fost scris așa cum este. Conform codului programului, substituenții de proiect și soluție, cum ar fi `$(ProjectDir)`, sunt înlocuiți în căile directivelor; am încercat numai cazul textului.

## Salvarea unui șablon {#saving-a-template}

Am deschis `Hello.tt`, am schimbat `v1` în `v2` și am salvat fișierul. `Hello.txt` conținea apoi `v2` fără să rulez comanda din nou.

## Generați o clasă care rulează la execuție {#generate-a-class-that-runs-at-run-time}

Cu generatorul `TextTemplatingFilePreprocessor`, ieșirea nu este textul, ci o clasă C#. Pentru un șablon `Pre.tt` a scris `Pre.cs` cu spațiul de nume `T4Demo` și o clasă `Pre`, cu o metodă `TransformText()` și o clasă de bază `PreBase`. Nu am compilat un program care să o apeleze.

## Erori într-un șablon {#errors-in-a-template}

Un șablon cu o eroare de sintaxă (`<# int x = ; #>` la linia 2) nu scrie niciun fișier de ieșire. Salvarea șablonului a pus o intrare în **Lista erorilor**: „Invalid expression term ';'”, cu fișierul `Broken.tt`, linia 2 și coloana 10. Categoria **Instrument personalizat** a panoului **Ieșire** avea același mesaj, după linia „Custom tool 'TextTemplatingFileGenerator' failed for” și calea șablonului.

Când eroarea era într-un fișier inclus (`<#@ include file="Common.ttinclude" #>`), intrarea numea `Common.ttinclude` și linia din acel fișier. După ce am corectat eroarea și am salvat din nou șablonul, intrarea a dispărut, iar fișierul de ieșire a fost scris.

## Neîncercate {#not-tried}

- Windows și Linux.
- Șablonul **Text Template (.tt)** din fereastra Element nou și comenzile din clic dreapta ale panoului Proiecte pentru un șablon.
- Șabloanele în Visual Basic și directivele `assembly` și `parameter`.
- Un șablon într-un proiect diferit de Console App.
