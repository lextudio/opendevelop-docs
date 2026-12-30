<!-- Az OpenDevelopból készítette a scripts/generate-walkthroughs.mjs. Ne szerkessze: a szöveget az IDE-ben módosítsa. -->

# Kód generálása sablonnal

Írassa meg egy T4-sablonnal azt a kódot, amelyet kézzel fárasztó volna megírni.

Ez az IDE **Kód generálása sablonnal** című útmutatója. Az IDE-ben a **Súgó > Útmutatók** ugyanezeket a lépéseket mutatja, és megjelöli, amit már elvégzett. A webes verzióban nem érhető el.

## 1. Program létrehozása {#create}

Válassza a Fájl > Új > Megoldás parancsot. Az ablakban válassza a „Console App” sablont, adjon meg egy nevet, és hozza létre a megoldást.

## 2. A sablon megírása {#template}

A „Projektek” panelen kattintson a jobb gombbal a projektre, és válassza a Hozzáadás > Új elem parancsot. Válassza a „Text Template (.tt)” sablont, adja neki a Planets.tt nevet, és cserélje le a fájl szövegét ezekre a sorokra:

```text
<#@ template language="C#" #>
<#@ output extension=".cs" #>
static class Planets
{
<# foreach (var name in new[] { "Mercury", "Venus", "Earth" }) { #>
    public const string <#= name #> = "<#= name #>";
<# } #>
}
```

A \<# és a #> közötti szöveg C#-kód, amely lefut. Minden más az eredménybe kerül.

Mentse a fájlt, majd jelölje késznek ezt a lépést.

## 3. A sablon futtatása {#process}

A parancs futtatja a megoldás összes sablonját, és a Planets.tt mellé írja a Planets.cs fájlt. A sablon mentése ugyanezt teszi.

Gomb az IDE-ben: **T4-sablonok feldolgozása**

## 4. A generált kód használata {#use}

Cserélje le a Program.cs szövegét erre a sorra, és nyomja le az F5 billentyűt. A program ezt írja ki: Earth.

```csharp
Console.WriteLine(Planets.Earth);
```

Adjon egy bolygót a sablonhoz, és mentse; ekkor az osztályban is szerepelni fog. A Planets.cs fájlt soha ne módosítsa kézzel.

## További információ {#read-more}

- [Text templates (T4)](../../../manual/text-templates.md)
