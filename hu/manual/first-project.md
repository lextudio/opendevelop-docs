---
description: Hozza létre, állítsa össze és futtassa az első C#-konzolalkalmazását az OpenDevelopban, és nyisson meg egy már meglévő projektet.
---

# Az első projekt

Ezen a lapon létrehoz egy konzolalkalmazást, összeállítja, és futtatja.

A telepített verzióról szól. A [webes verzió](web.md) kevesebb projekttípust futtat, és [saját lépései vannak](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Ha az IDE-ben szeretné követni a lépéseket, használjon útmutatót: [Meglévő projekt megnyitása](walkthroughs/open-existing-project.md), [C# tanulása](walkthroughs/learn-csharp.md), [Az első konzolprogram](walkthroughs/first-console-program.md), [Ismerkedés a Visual Basickel](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## A projekt létrehozása {#create-the-project}

1. Válassza a **Fájl > Új > Megoldás** parancsot. Megnyílik az Új projekt ablak. Eltarthat egy ideig, amíg a sablonlista betöltődik.
2. Írja be a `console` szót a keresőmezőbe, jelölje ki a **Console App** sablont, és válassza a **Tovább** gombot. A sablonok a .NET SDK-ból származnak, ezért a `dotnet new install` paranccsal telepített sablonok is szerepelnek a listában.
3. Adja meg a `HelloWorld` projektnevet, és válasszon helyet. A megoldás ugyanezt a nevet kapja, ha nem módosítja.
4. Hagyja bejelölve a **Könyvtár létrehozása a megoldásnak** jelölőnégyzetet, és válassza a **Létrehozás** gombot.

Az OpenDevelop létrehoz egy `HelloWorld.slnx` megoldásfájlt és egy mappát a projektnek, majd megnyitja a megoldást. A **Projektek** panel mutatja a tartalmát, és a `Program.cs` megnyílik a szerkesztőben. Ha nem nyílik meg, kattintson rá duplán a panelen; ezt a lépést a végleges verzióban nem próbáltam ki.

![Az új megoldás a Projektek panelen és a Program.cs a szerkesztőben](../../manual/images/first-project.png)

Egy sablonnak saját beállításai is lehetnek, például a célkeretrendszer. Ezek az ablak második lépésében, a név mellett találhatók. Mindkét lépést a [Projekttípusok és nyelvek](templates.md) lap írja le.

## Összeállítás és futtatás {#build-and-run}

1. Válassza az **Összeállítás > Megoldás összeállítása** parancsot, vagy nyomja le a Ctrl+Shift+B (macOS-en Cmd+Shift+B) billentyűkombinációt. A **Kimenet** panel mutatja, mit csinál az összeállítás. Ha hibákat talál a kódban, a **Hibalista** panel felsorolja őket; duplán kattintva egy hibára odaugorhat.
2. Válassza a **Hibakeresés > Futtatás hibakereső nélkül** parancsot, vagy nyomja le a Ctrl+F5 (macOS-en Alt+F5) billentyűkombinációt. A program elindul.
3. Ha inkább a hibakeresőben szeretné futtatni, nyomja le az F5 billentyűt. A [Hibakeresés](debugging.md) lap bemutatja, mit tehet ott.

## Meglévő projekt megnyitása {#open-a-project-you-already-have}

Válassza a **Fájl > Megnyitás > Projekt/megoldás** parancsot, és jelöljön ki egy megoldást vagy projektfájlt. A projekteknek [SDK-stílusúnak](projects.md#sdk-style) kell lenniük; a régebbieket előbb alakítsa át.

Ha a mappa új az OpenDevelop számára, először megkérdezi, megbízik-e benne. Egy projekt összeállítása, egy tervező megnyitása vagy egy elemző futtatása kódot hajthat végre ebből a mappából, ezért csak akkor válassza a **Megbízás a mappában** gombot, ha tudja, honnan származik. Egyébként válassza a **Korlátozott mód** gombot: a fájlokat alapvető színezéssel olvashatja és szerkesztheti, de nem állíthatja össze, nem futtathatja és nem tesztelheti, és hibakeresést sem végezhet bennük.

Az **Eszközök > Munkaterület-megbízhatóság** parancs megjeleníti az Ön által megbízhatónak jelölt mappákat, és lehetővé teszi, hogy megbízzon a megnyitott mappában, vagy visszavonja a megbízást.

Az OpenDevelopban létrehozott megoldás megbízható: létrehoztam egy konzolprojektet, és azonnal össze is állítottam.

## Hozzáadás a megoldáshoz {#add-to-the-solution}

- Új fájl vagy mappa: kattintson a jobb gombbal a projektre a **Projektek** panelen, és használja a **Hozzáadás** menüjét.
- Másik projekt: kattintson a jobb gombbal a megoldásra, és válassza a **Hozzáadás** menüt.
- NuGet-csomag: válassza a **Projekt > Csomagok kezelése** parancsot.

Ha a megoldásban több futtatható projekt van, jelölje ki az indítandót a **Projektek** panelen, és válassza a **Projekt > Beállítás indítási projektként** parancsot.
