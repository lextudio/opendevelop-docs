<!-- Skapad från OpenDevelop av scripts/generate-walkthroughs.mjs. Redigera inte: ändra texten i IDE:n. -->

# Publicera ett tillägg

Packa ditt tillägg, testa paketet och låt andra installera det från GitHub.

Det här är genomgången **Publicera ett tillägg** i IDE:n. Där visar **Hjälp > Genomgångar** samma steg och bockar av det du har gjort. Den finns inte i webbversionen.

## 1. Öppna ditt tillägg {#open}

Öppna lösningen för ett tillägg som fungerar. Genomgången "Skriv ett enkelt tillägg" visar hur man skriver ett.

## 2. Packa tillägget {#pack}

Högerklicka på projektet, välj "Öppna i terminal" och ange det här kommandot:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

I mappen bin/odaddin finns nu en fil med projektets namn som slutar på .odaddin.

Markera sedan steget som klart.

## 3. Testa paketet {#test}

Öppna "Verktyg > Tilläggshanteraren", välj "Installera från arkivfil" och välj filen. Starta om OpenDevelop och prova tillägget så som dina användare kommer att göra.

Markera sedan steget som klart.

## 4. Publicera tillägget på GitHub {#release}

Lägg koden i en offentlig GitHub-lagringsplats. Skapa en release där med taggen v1.0.0 och bifoga filen, på webbplatsen eller med GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

Taggen måste stämma överens med paketets version.

Markera sedan steget som klart.

## 5. Berätta för andra hur de installerar det {#users}

Användarna anger din lagringsplats som owner/name i "Verktyg > Inställningar > Tillägg > Betrodda lagringsplatser". Sedan erbjuder Tilläggshanteraren ditt tillägg och dess uppdateringar. Ett tillägg har alla rättigheter som dess användare har, så berätta vem du är.

Markera sedan steget som klart.

## 6. Lär dig mer {#more}

Guiden tar upp reglerna för versioner och de andra sätten att publicera.

[Öppna guiden](../../../extensibility/publishing.md)

## Läs mer {#read-more}

- [AddIns](../../../manual/addins.md)
