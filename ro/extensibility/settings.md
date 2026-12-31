# Setări

Declarați o setare, iar OpenDevelop îi stochează valoarea și o arată pe pagina extensiei din **Instrumente > Opțiuni**.

```csharp
public static class HelloSettings
{
	[Contribution]
	public static Setting<string> Greeting { get; } = Setting.String("helloCommand.greeting", "Greeting", "Hello");
}
```

Argumentele sunt id-ul, numele pe care îl văd utilizatorii și valoarea implicită. Începeți id-ul cu numele extensiei și nu îl schimbați mai târziu: valoarea stocată aparține id-ului.

## Tipuri de setări {#kinds-of-settings}

| Metodă | Valoare |
|---|---|
| `Setting.Boolean` | `bool` |
| `Setting.String` | `string` |
| `Setting.Integer`, `Setting.Decimal` | Un număr, cu minim și maxim opționale |
| `Setting.Enum` | Una dintre mai multe intrări cu nume |
| `Setting.FormattedString` | Text într-un format cunoscut, cum ar fi o cale, o dată sau un URI |
| `Setting.StringArray`, `Setting.EnumArray`, `Setting.ObjectArray` | O listă |

`Setting.FormattedString` cu `SettingStringFormat.Secret()` maschează textul pe pagina de opțiuni. Valoarea este stocată ca orice altă setare și **nu este criptată**, așa că nu o folosiți pentru parole sau token-uri.

## Citire și scriere {#read-and-write}

```csharp
string greeting = await Extensibility.Settings().ReadEffectiveValueAsync(HelloSettings.Greeting, cancellationToken);
await Extensibility.Settings().WriteValueAsync(HelloSettings.Greeting, "Good morning", cancellationToken);
```

`ReadEffectiveValueAsync` returnează valoarea implicită dacă utilizatorul nu a ales una. Pentru a scrie mai multe setări împreună, folosiți `WriteAsync`. Pentru a fi anunțat despre modificări, folosiți `SubscribeAsync` și eliberați rezultatul când ați terminat.

## Aranjați pagina {#arrange-the-page}

Setați `Description` pentru a explica o setare și `ParentCategory` pentru a grupa setările sub un titlu. `EnabledWhen` și `VisibleWhen` fac ca o setare să depindă de alta.

## Restabilirea valorilor implicite {#reset-to-defaults}

O pagină ale cărei valori sunt păstrate de extensia însăși (un `ExternalSettingsProvider`) poate oferi **Restabilește valorile implicite**. Atribuiți `DefaultValue` fiecărei setări care are o valoare implicită:

```csharp
setting.DefaultValue = "Hello";
```

Butonul pune valorile implicite în pagină, iar ele sunt stocate când utilizatorul alege **OK**. O setare fără valoare implicită rămâne așa cum este. Valoarea este citită o singură dată, când se compilează extensia, așa că nu trebuie să depindă de calculator.

`DefaultValue` face parte din versiunea 1.3 a API-ului de extensii. O extensie compilată cu el are nevoie de OpenDevelop 6.0.1 sau mai nou.

Mai mulți membri se găsesc în [referință](../../extensibility/reference/OpenDevelop.Extensibility.Settings.md).
