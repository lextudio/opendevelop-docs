<!-- Generat din OpenDevelop de scripts/generate-walkthroughs.mjs. Nu editați: modificați textul în IDE. -->

# Publicați un supliment

Împachetați suplimentul, testați pachetul și permiteți altora să îl instaleze de pe GitHub.

Acesta este ghidul pas cu pas **Publicați un supliment** din IDE. Acolo, **Ajutor > Ghiduri pas cu pas** afișează aceiași pași și îi bifează pe cei făcuți. Nu există în versiunea web.

## 1. Deschideți suplimentul {#open}

Deschideți soluția unui supliment care funcționează. Ghidul „Scrieți un supliment simplu” arată cum se scrie unul.

## 2. Împachetați suplimentul {#pack}

Faceți clic dreapta pe proiect, alegeți „Deschide în terminal” și introduceți această comandă:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

Folderul bin/odaddin conține acum un fișier cu numele proiectului, care se termină în .odaddin.

Apoi marcați acest pas ca terminat.

## 3. Testați pachetul {#test}

Deschideți „Instrumente > Managerul de suplimente”, alegeți „Instalează din arhivă” și selectați fișierul. Reporniți OpenDevelop și încercați suplimentul așa cum îl vor folosi utilizatorii.

Apoi marcați acest pas ca terminat.

## 4. Publicați pe GitHub {#release}

Puneți codul într-un depozit GitHub public. Creați acolo un release cu tagul v1.0.0 și atașați fișierul, pe site sau cu GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Tagul trebuie să corespundă cu versiunea pachetului.

Apoi marcați acest pas ca terminat.

## 5. Spuneți-le altora cum să îl instaleze {#users}

Utilizatorii introduc depozitul dumneavoastră sub forma owner/name în „Instrumente > Opțiuni > Suplimente > Depozite de încredere”. „Managerul de suplimente” oferă apoi suplimentul și actualizările lui. Un supliment are toate drepturile utilizatorului său, așa că spuneți cine sunteți.

Apoi marcați acest pas ca terminat.

## 6. Învățați mai departe {#more}

Ghidul conține regulile pentru versiuni și celelalte moduri de publicare.

[Deschide ghidul](../../../extensibility/publishing.md)

## Mai multe informații {#read-more}

- [AddIns](../../../manual/addins.md)
