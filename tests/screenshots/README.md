# Pictures of the IDE

Bookshop is a small solution for screenshots: a library, a Windows Forms program and four unit tests. One test fails on purpose: an order of exactly 100 should get
the discount, but `Order.Total` asks for `subtotal > 100`. Do not repair it. Copy the folder to a short path, such as `C:\src\Bookshop`, before you open it.

## Rules for every picture

1. No empty pad. A pad that has nothing to say in this scene is not in the layout.
2. All pads show the same thing from different sides: what is selected in one is visible in the others.
3. A picture has one sentence that it proves. What does not help the sentence goes.
4. The content is real. Nothing is painted in later.
5. No temporary folders, names of users or machines, other programs, popups, or the mark of an unsaved file.
6. The window is 1600 x 1000 at 200 %, so the picture has 3200 x 2000 pixels. A README shows it about 850 wide: look at it at that size too. The editor font has size 15.
7. Light theme, English, a clean configuration folder (`-configdir:`), and the layout of the scene.
8. Take the picture when nothing changes any more: the build is finished, the design is drawn, the reference counts are there, the status bar shows no progress.

The layout files have the format of `data/layouts` in OpenDevelop.

## Debugging

Layout: `Debugging.layout.xml`. Sentence: the test, the line, the values and the reason are in one window.

- Left, Unit Tests: all four tests ran before; `Discount_starts_at_100` is red, three are green.
- Middle, `Order.cs`, stopped at a breakpoint on `return subtotal - discount + shipping;`. The values beside the code say subtotal 100, discount 0, shipping 0.
- Bottom left, Local variables: `this` and `Lines` are unfolded with two rows (Moby Dick 2 x 30, Dracula 1 x 40), then subtotal, discount and shipping. The tab behind it is Call Stack.
- Bottom right, Watch: `subtotal > 100` false, `subtotal >= 100` true, `Lines.Count` 2, `Customer` "Ada Lovelace".
- If the Unit Tests pad does not keep the results while one test is debugged: Projects on the left instead, and Call Stack beside Local variables.

Actions of DevFlow that help: `od.unit-test.run`, `od.debug.set-breakpoint`, `od.debug.add-watch`, `od.unit-test.debug-one`; `od.debug.pad-snapshot` and `od.debug.inline-info` tell
whether the values are there.

## Windows Forms

Layout: `Forms.layout.xml`. Sentence: the form, its code and its properties belong together.

- Left, Tools: the group Common Controls is open, Button is visible.
- Middle, above: `OrderForm` at 100 %, filled with the same order (Moby Dick, Dracula, Total: 90.00). The button Add is selected, with its handles.
- Middle, below or beside: `OrderForm.cs` at `AddClicked`, the handler of this button.
- Right, Properties: `addButton`, with its text and font in view, or its events with `AddClicked`.
