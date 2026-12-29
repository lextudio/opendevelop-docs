<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Eine Web-App mit Blazor schreiben

Erstellen Sie eine Seite, die auf den Benutzer reagiert, in C# und ohne JavaScript.

Dies ist die Einführung **Eine Web-App mit Blazor schreiben** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben. In der Webversion gibt es sie nicht.

## 1. Eine Blazor-App erstellen {#create}

Wählen Sie „Blazor-Web-App“ (Blazor Web App), geben Sie einen Namen ein und erstellen Sie die Projektmappe.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Die Beispielseiten ansehen {#run}

Drücken Sie F5. Die App wird im Browser geöffnet. Die Schaltfläche auf der Seite Counter führt die C#-Methode in Components/Pages/Counter.razor aus.

Schaltfläche in der IDE: **Debuggen starten**

## 3. Eine Seite hinzufügen {#page}

Beenden Sie das Programm mit Umschalt+F5. Erstellen Sie im Ordner Components/Pages eine leere Datei namens Greeting.razor und schreiben Sie diese Zeilen hinein:

```razor
@page "/greeting"
@rendermode InteractiveServer

<h1>Greeting</h1>

<input @bind="name" @bind:event="oninput" />
<p>Hello, @name!</p>

@code {
    string name = "world";
}
```

@bind verbindet das Textfeld in beide Richtungen mit der Variablen.

## 4. Einen Link zur Seite hinzufügen {#link}

Öffnen Sie Components/Layout/NavMenu.razor und fügen Sie diese Zeilen über \</nav> ein:

```xml
<div class="nav-item px-3">
    <NavLink class="nav-link" href="greeting">Greeting</NavLink>
</div>
```

Drücken Sie F5, wählen Sie Greeting und geben Sie einen Namen ein. Der Text darunter ändert sich mit jedem Tastendruck.

Markieren Sie diesen Schritt dann als erledigt.

## 5. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in Counter.razor in den Rand links neben der Zeile mit currentCount++, um einen Haltepunkt zu setzen. Drücken Sie F5 und klicken Sie auf die Schaltfläche der Seite Counter: Das Programm hält an dieser Zeile an. F5 setzt fort.

## Mehr dazu {#read-more}

- [Web projects](../../../manual/web-projects.md)
