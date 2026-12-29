<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Your first console program

Write a game in which you guess a number, play it, and look inside it.

This is the walkthrough **Your first console program** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done.

## 1. Create a console program {#create}

Choose Console App, enter a name and create the solution.

Button in the IDE: **New Solution**

## 2. Write the game {#write}

Open Program.cs from the Projects pad and replace its text with these lines:

```csharp
int secret = Random.Shared.Next(1, 11);
int guess = 0;
while (guess != secret)
{
    Console.Write("A number from 1 to 10: ");
    int.TryParse(Console.ReadLine(), out guess);
    Console.WriteLine(guess < secret ? "Too small" : guess > secret ? "Too big" : "Right!");
}
```

## 3. Run the program {#run}

Press F5. The program asks for a number in the Terminal pad. Click there, type a number and press Enter, until it is the right one.

Button in the IDE: **Start Debugging**

## 4. Stop at a breakpoint {#breakpoint}

Click in the margin to the left of the line with int.TryParse to set a breakpoint, and press F5. The program stops at this line. Point at secret, and you know the number before you guess. F5 continues, F10 goes to the next line.

## Read more {#read-more}

- [Your first project](../first-project.md)
- [Debugging](../debugging.md)
