# A .NET-futtatókörnyezet és a .NET SDK

Az OpenDevelop két külön szerepben használja a .NET-et. Ez a lap elmagyarázza őket, hogy tudja, melyik telepítésből ered egy probléma. SDK választásáról lásd: [Az OpenDevelop telepítése](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Meglévő projekt megnyitása](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## A futtatókörnyezet futtatja az IDE-t {#the-runtime-runs-the-ide}

Maga az OpenDevelop is .NET-program. A .NET 11-futtatókörnyezetre van szüksége, és induláskor választja ki. Ez a választás csak azt dönti el, hogyan fut az IDE. Azt nem, hogyan állítja össze a projektjeit.

## Az SDK állítja össze a projektjeit {#the-sdk-builds-your-projects}

A visszaállítás, az összeállítás, a futtatás, a hibakeresés és a tesztelés az **Eszközök > Beállítások > Általános > .NET SDK** lapon kiválasztott SDK-t használja. Ha nem választott, az OpenDevelop annak a .NET-telepítésnek az SDK-ját használja, amellyel elindult.

Az OpenDevelop nem keres másik SDK-t, ha egy összeállítás meghiúsul. Ha egy projekthez újabb SDK kell, válasszon egyet a beállításokban; ez az egyetlen hely, ahol a választás történik. Az olyan környezeti változók, mint a `DOTNET_ROOT`, sem bírálják felül.

## Miért vannak külön {#why-the-two-are-kept-apart}

Egy összeállítás elejétől a végéig egyetlen SDK-t használ. Ha egy összeállításban két telepítés részei keverednek, az MSBuild olyan hibákkal hiúsulhat meg, amelyek egyáltalán nem mutatnak az okra, például `MSB4018` vagy `MSB4216`. Ha az összeállítás a kiválasztott SDK-nál marad, ez elkerülhető, és az OpenDevelopban az összeállítás ugyanúgy viselkedik, mint a `dotnet build` ugyanazzal az SDK-val.
