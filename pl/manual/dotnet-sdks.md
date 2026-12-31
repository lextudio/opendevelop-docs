# Środowisko uruchomieniowe .NET i zestaw .NET SDK

OpenDevelop używa .NET w dwóch oddzielnych rolach. Ta strona je wyjaśnia, abyś wiedział, z której instalacji pochodzi problem. Aby wybrać zestaw SDK, zobacz [Instalowanie OpenDevelop](installation.md#choose-the-net-sdk).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Aby wykonywać kroki w środowisku IDE, użyj przewodnika: [Otwórz projekt, który już masz](walkthroughs/open-existing-project.md).
<!-- /walkthroughs -->

## Środowisko uruchomieniowe uruchamia środowisko IDE {#the-runtime-runs-the-ide}

OpenDevelop sam jest programem .NET. Potrzebuje środowiska uruchomieniowego .NET 11 i wybiera je podczas uruchamiania. Ten wybór decyduje tylko o tym, jak działa środowisko IDE. Nie decyduje o tym, jak budowane są Twoje projekty.

## Zestaw SDK buduje Twoje projekty {#the-sdk-builds-your-projects}

Przywracanie, budowanie, uruchamianie, debugowanie i testowanie używają zestawu SDK wybranego w **Narzędzia > Opcje > Ogólne > .NET SDK**. Jeśli żadnego nie wybrano, OpenDevelop używa zestawu SDK z instalacji .NET, z którą się uruchomił.

OpenDevelop nie szuka innego zestawu SDK, gdy budowanie się nie powiedzie. Jeśli projekt potrzebuje nowszego zestawu SDK, wybierz go w opcjach; to jedyne miejsce, w którym dokonuje się tego wyboru. Zmienne środowiskowe, takie jak `DOTNET_ROOT`, też go nie zastępują.

## Dlaczego są rozdzielone {#why-the-two-are-kept-apart}

Jedno budowanie używa jednego zestawu SDK od początku do końca. Gdy w jednym budowaniu mieszają się części dwóch instalacji, MSBuild może zawieść z błędami, które nie wskazują nigdzie w pobliże przyczyny, takimi jak `MSB4018` lub `MSB4216`. Trzymanie budowania przy wybranym zestawie SDK pozwala tego uniknąć i sprawia, że budowanie w OpenDevelop zachowuje się jak `dotnet build` z tym samym zestawem SDK.
