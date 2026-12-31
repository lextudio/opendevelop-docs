# Runtime-ul .NET și SDK-ul .NET

OpenDevelop folosește .NET în două roluri separate. Această pagină le explică, ca să știți din ce instalare provine o problemă. Pentru a alege un SDK, consultați [Instalarea OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Pentru a urma pașii în IDE, folosiți un ghid pas cu pas: [Deschideți un proiect pe care îl aveți deja](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Runtime-ul rulează IDE-ul {#the-runtime-runs-the-ide}

OpenDevelop este el însuși un program .NET. Are nevoie de runtime-ul .NET 11 și alege acel runtime la pornire. Această alegere decide numai cum rulează IDE-ul. Nu decide cum se compilează proiectele dumneavoastră.

## SDK-ul vă compilează proiectele {#the-sdk-builds-your-projects}

Restaurarea, compilarea, rularea, depanarea și testarea folosesc SDK-ul selectat în **Instrumente > Opțiuni > General > .NET SDK**. Dacă nu ați selectat niciunul, OpenDevelop folosește SDK-ul din instalarea .NET cu care a pornit.

OpenDevelop nu caută alt SDK când o compilare eșuează. Dacă un proiect are nevoie de un SDK mai nou, selectați unul în opțiuni; acela este singurul loc unde se face alegerea. Nici variabilele de mediu precum `DOTNET_ROOT` nu o suprascriu.

## De ce cele două sunt ținute separat {#why-the-two-are-kept-apart}

O compilare folosește un singur SDK de la început până la sfârșit. Când într-o compilare se amestecă părți din două instalări, MSBuild poate eșua cu erori care nu indică deloc cauza, cum ar fi `MSB4018` sau `MSB4216`. Păstrarea compilării la SDK-ul selectat evită acest lucru și face ca o compilare în OpenDevelop să se comporte ca `dotnet build` cu același SDK.
