<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Använd terminalen

Kör kommandoradsverktyg bredvid din kod, i rätt mapp.

Det här är genomgången **Använd terminalen** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna en terminal {#open}

Panelen "Terminal" är en kommandorad inuti OpenDevelop. Den startar i lösningens mapp. Ctrl och tangenten med grav accent (\`) öppnar den också.

Knapp i IDE:n: **Öppna terminalen**

## 2. Kör ett kommando {#run}

Ange det här kommandot. Det listar de .NET SDK:er som finns på din dator:

```bash
dotnet --list-sdks
```

Markera sedan steget som klart.

## 3. Arbeta med två terminaler {#second}

Välj "Dela terminalen vänster och höger" i panelens verktygsfält. En server kan köras på ena sidan medan du arbetar på den andra. "Avsluta terminalen" avslutar den aktuella terminalen.

Markera sedan steget som klart.

## 4. Starta i en annan mapp {#folder}

Högerklicka på ett projekt eller en fil i panelen "Projekt" och välj "Öppna i terminal". Den nya terminalen startar i den mapp där projektet eller filen ligger.

Markera sedan steget som klart.

## 5. Skicka text från redigeraren {#send}

Markera ett kommando i en fil, till exempel i en README, högerklicka på det och välj "Skicka till terminal".

Markera sedan steget som klart.

## Läs mer {#read-more}

- [The terminal](../../../manual/terminal.md)
