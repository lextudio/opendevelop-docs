<!-- Generated from OpenDevelop by scripts/generate-walkthroughs.mjs. Do not edit: change the text in the IDE. -->

# Write a TypeScript program

Create, run and debug a program for Node.js. Node.js must be installed.

This is the walkthrough **Write a TypeScript program** of the IDE. There, **Help > Walkthroughs** shows the same steps and ticks what you have done. It is not in the web version.

## 1. Create a program {#create}

Choose File > New > Solution. In the window, choose Node Project, set the language to TypeScript, enter a name and create the solution.

## 2. Write the program {#write}

Open index.ts in the folder src and replace its text with these lines:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

Completion of names and error marks come from the TypeScript language server, which you install once. Save the file, open the Terminal pad, run this line, and restart OpenDevelop:

```bash
npm install -g typescript
```

Without the server, the editor only colors the text. Then leave out the next step.

## 3. Let the compiler find a mistake {#type}

Add the number 7 to the list words. The editor marks a mistake where words is given to longest, because the function takes only texts. Remove the number again.

Then mark this step as done.

## 4. Run the program {#run}

Press F5. The first build downloads the TypeScript compiler with npm, so it takes longer. The program prints apple in the Output pad.

## 5. Stop at a breakpoint {#breakpoint}

Click in the margin to the left of the line with return to set a breakpoint, and press F5. The program stops there, and the Local variables pad (View > Debug > Local variables) shows list. F5 continues.

## Read more {#read-more}

- [Projects and solutions](../projects.md#node-projects)
- [Debugging](../debugging.md)
