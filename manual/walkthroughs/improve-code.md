<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Read and improve code

Find your way through code, rename a method everywhere, and let the editor change code for you.

This is the walkthrough **Read and improve code** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a program {#create}

Create a console program in C# and replace the text of Program.cs with these lines:

```csharp
var cart = new Cart();
cart.Add("Tea", 4.50m);
cart.Add("Mug", 9.00m);
Console.WriteLine(cart.Sum());

class Cart
{
    readonly List<(string Name, decimal Price)> items = new();

    public void Add(string name, decimal price) => items.Add((name, price));

    public decimal Sum()
    {
        decimal result = 0;
        foreach (var item in items)
            result += item.Price;
        return result;
    }
}
```

## 2. Go to the definition {#definition}

Hold Ctrl and click Sum in the line that begins with Console. The caret goes to the method. F12 does the same.

Then mark this step as done.

## 3. Find where something is used {#references}

Put the caret on items and press Shift+F12. The Search Results pad lists every use in the solution. A double-click goes there.

Then mark this step as done.

## 4. Rename a method {#rename}

Put the caret on Sum, press Ctrl+R, Ctrl+R and enter Total. The call changes too, in every file of the solution.

Then mark this step as done.

## 5. Use the light bulb {#bulb}

Put the caret on foreach. A light bulb appears; click it to see what the editor can change for you, such as turning the loop into a for loop. Ctrl+Z takes the change back.

Then mark this step as done.

## 6. Tidy up {#format}

Remove some spaces at the beginning of lines and press Ctrl+K, Ctrl+D. The editor puts them back. Tools > Options > Text Editor > Behavior can do this each time you save.

Then mark this step as done.

## Read more {#read-more}

- [Editing code](../editor.md)
