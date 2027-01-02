# Keskustelu ja tekoälyn koodintäydennys

Keskustelu-ikkuna on osa OpenDevelopia. Sen mukana ei tule tekoälymallia. Se toimii Codexin, Claude Coden ja OpenCoden komentorivityökalujen kanssa, jotka asennat ja joihin kirjaudut itse. Apuohjelma [Copilot CLI for Chat](#github-copilot) lisää GitHub Copilotin. Se, mitä lähetät, ja sen ympärillä oleva koodi menee käyttämäsi työkalun palveluun sen ehtojen mukaisesti.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Jos haluat seurata vaiheita IDE:ssä, käytä opastusta: [Ota Keskustelu käyttöön](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Keskustelu {#chat}

Avaa se valitsemalla **Näytä > Keskustelu**. Voit valita mallin sekä sen päättelyn tason ja nopean tilan, jos mallissa on ne. Kun agentti työskentelee, voit lähettää toisen viestin: se voi ohjata vastausta, odottaa jonossa tai pysäyttää vastauksen ja lähteä heti.

Agentit voivat lukea sen, minkä IDE tietää: avoimen asiakirjan tallentamattomine muutoksineen, **Virheluettelon**, ratkaisun, pysäytetyn ohjelman kutsupinon ja muuttujat sekä viimeisimmät testitulokset. Ne eivät voi käynnistää koontia tai testiajoa tällä tavalla. Se, mitä agentti lukee, menee sen työkalun palveluun viestiesi tavoin.

Voit myös antaa agenteille omia MCP-palvelimiasi, kerralla kaikille, kohdassa **Työkalut > Asetukset > Työkalut > MCP-palvelimet**. Avoimen ratkaisun kansiossa oleva `.mcp.json`-tiedosto lisää palvelimensa, kun [luotat kansioon](workspace-trust.md). En ole kokeillut tätä.

## GitHub Copilot {#github-copilot}

Apuohjelma **Copilot CLI for Chat**, joka löytyy kohdasta [Ylimääräiset apuohjelmat](extra-addins.md), lisää GitHub Copilot CLI:n Keskustelu-ikkunan agentteihin. Asenna Copilot CLI 1.0 tai uudempi komennolla `npm install -g @github/copilot` ja kirjaudu sisään komennolla `copilot login`. Jos OpenDevelop ei löydä sitä, aseta muuttujaan `OD_COPILOT_BIN` sen koko polku. Kehittäjät asensivat apuohjelman OpenDevelop 6.0.2:een Ubuntussa ja löysivät Copilot CLI:n agenttien luettelosta merkittynä asentamattomaksi. Keskustelua sen kanssa ei kokeiltu.

## Tekoälyn koodintäydennys {#ai-code-completion}

Keskustelussa valitsemasi agentti voi ehdottaa koodia kohdistimen kohdalle. Pyydä ehdotus painamalla **Alt+\\** ja hyväksy se painamalla **Sarkain**. Kirjoittamisen aikaiset ehdotukset ovat oletuksena pois käytöstä. Jos haluat käyttää täydennykseen toista agenttia tai mallia, avaa **Työkalut > Asetukset > Tekstieditori > Tekoälytäydennys**.

## Mitä kokeiltiin {#what-was-tried}

macOS:ssä Apple-sirulla version 6.0.0 testiversiolla IDE:n automaation kautta: **Näytä > Keskustelu** on olemassa, ja C#-tiedoston editori tarjoaa Keskustelun täydennyslähteen. En lähettänyt viestiä enkä pyytänyt ehdotusta, joten kaikki muu tällä sivulla on peräisin julkaisutiedotteesta. Windowsia ja Linuxia ei kokeiltu.
