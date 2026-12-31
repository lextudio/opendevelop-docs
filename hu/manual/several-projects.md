# Több projekt egy megoldásban

Egy valódi program gyakran több projektből áll: egy alkalmazásból és az általa használt osztálykönyvtárból. Ez a lap pontosan ezt építi fel és futtatja. A **Projektek** panel további parancsairól lásd: [Projektek és megoldások](projects.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Munka több projekttel](walkthroughs/several-projects.md).
<!-- /walkthroughs -->

## Kezdje az alkalmazással {#start-with-the-app}

Hozzon létre egy `App` nevű **Console App** projektet az [Az első projekt](first-project.md) lap szerint. A megoldása `App.slnx`.

## Osztálykönyvtár hozzáadása {#add-a-class-library}

Kattintson a jobb gombbal a megoldásra a **Projektek** panelen, és válassza a **Hozzáadás > Új projekt** parancsot egy második projekt hozzáadásához, például egy `Lib` nevű **Osztálykönyvtár** hozzáadásához. A **Hozzáadás > Meglévő projekt** a lemezen már meglévő projektet adja hozzá. Ehhez a laphoz a kódtár az IDE-n kívül készült, és az `App.slnx` fájlhoz adtuk; az **Új projekt** lépést nem futtattuk.

Adjon a kódtárnak egy osztályt:

```csharp
namespace Lib;

public static class Greeter
{
    public static string Hello(string name) => $"Hello, {name}!";
}
```

A kódtárnak ugyanazt a .NET-verziót vagy régebbit kell céloznia, mint az alkalmazásnak. Ha újabbat céloz, az összeállítás `NU1201: Project Lib is not compatible with net10.0` üzenettel leáll. Módosítsa a kódtár projektfájljában a `TargetFramework` értékét az alkalmazás verziójára. A konzolalkalmazás sablonja .NET 10-et kínál, ha a futtatókörnyezete telepítve van, az Osztálykönyvtár sablon pedig kínálhat .NET 11-et, ezért ellenőrizze.

## A hivatkozás hozzáadása {#add-the-reference}

1. Kattintson a jobb gombbal az `App` projektre, és válassza a **Hivatkozás hozzáadása** parancsot, vagy jelölje ki, és válassza a **Projekt > Hivatkozás hozzáadása** parancsot.
2. A **Hivatkozás hozzáadása - App** ablakban a **Projektek** lap a megoldás többi projektjét sorolja fel. Jelölje be a `Lib` jelölőnégyzetét.
3. Válassza a **Hozzáadás** gombot.

Az `App.csproj` fájlban ezután van egy `<ProjectReference Include="../Lib/Lib.csproj" />` sor. A **Tallózás** lap helyette egy szerelvényt ad hozzá a lemezről. Ha a megoldásban nincs másik projekt, a **Projektek** lap ezt jelzi.

## Használat és futtatás {#use-it-and-run}

Cserélje le a `Program.cs` kódját:

```csharp
Console.WriteLine(Lib.Greeter.Hello("OpenDevelop"));
```

Válassza az **Összeállítás > Megoldás összeállítása** parancsot. Az összeállítás előbb a `Lib`, majd az `App` projektet készíti el, mert az `App` hivatkozik rá. Futtassa az `App` programot a **Hibakeresés > Futtatás hibakereső nélkül** paranccsal. A program a `Hello, OpenDevelop!` szöveget írja ki.

## Melyik projekt indul {#which-project-starts}

A futtatás és a hibakeresés a kezdőprojektet indítja, itt az `App` projektet. Kódtár nem indítható. A kezdőprojekt módosításáról vagy több program együttes indításáról lásd: [A kezdőprojekt](projects.md#the-startup-project).
