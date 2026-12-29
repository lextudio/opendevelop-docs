<!-- Von scripts/generate-walkthroughs.mjs aus OpenDevelop erzeugt. Nicht bearbeiten: Ändern Sie den Text in der IDE. -->

# Ihr erstes WPF-Programm

Entwerfen Sie ein Fenster, lassen Sie eine Schaltfläche etwas tun und debuggen Sie es.

Dies ist die Einführung **Ihr erstes WPF-Programm** der IDE. Dort zeigt **Hilfe > Einführungen** dieselben Schritte und hakt ab, was Sie erledigt haben.

## 1. Ein WPF-Projekt anlegen {#create}

Wählen Sie eine WPF-Anwendung, geben Sie einen Namen ein und erstellen Sie die Projektmappe. „OpenAvalon WPF Application“ läuft unter Windows, macOS und Linux.

Schaltfläche in der IDE: **Neue Projektmappe**

## 2. Das Fenster entwerfen {#design}

Öffnen Sie MainWindow.xaml. Ziehen Sie einen Button aus dem Bereich „Toolbox“ auf das Fenster und ändern Sie seinen Content im Bereich „Eigenschaften“.

## 3. Die Schaltfläche etwas tun lassen {#code}

Doppelklicken Sie im Designer auf die Schaltfläche. Der Editor öffnet ihren Click-Handler. Schreiben Sie diese Zeile hinein:

C#:

```csharp
MessageBox.Show("Hello!");
```

Visual Basic:

```vb
MessageBox.Show("Hello!")
```

## 4. Das Programm ausführen {#run}

Drücken Sie F5 und klicken Sie im Fenster, das sich öffnet, auf Ihre Schaltfläche.

Schaltfläche in der IDE: **Debuggen starten**

## 5. An einem Haltepunkt anhalten {#breakpoint}

Klicken Sie in den Rand links neben der Zeile mit MessageBox.Show, um einen Haltepunkt zu setzen. Drücken Sie F5 und klicken Sie wieder auf die Schaltfläche: Das Programm hält in dieser Zeile an. F5 setzt fort, F10 geht zur nächsten Zeile.

## Mehr dazu {#read-more}

- [Visual designers](../../../manual/designers.md)
- [Visual Basic and F# with WPF and Windows Forms](../../../manual/vb-fsharp-desktop.md)
- [Your first OpenAvalon program](../../../ui-framework/first-program.md)
