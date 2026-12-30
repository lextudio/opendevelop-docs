<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# A sua primeira aplicação móvel

Prepare as ferramentas para Android ou iOS e depois compile, execute e depure uma aplicação.

Este é o guia passo a passo **A sua primeira aplicação móvel** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Instalar a carga de trabalho do .NET {#workload}

Abra o painel "Terminal" e execute esta linha para Android:

```bash
dotnet workload install android
```

Para iOS precisa de um Mac e desta linha:

```bash
dotnet workload install ios
```

Se o comando pedir direitos de administrador, coloque sudo antes dele no macOS e no Linux, ou execute-o como administrador no Windows.

## 2. Instalar as ferramentas da plataforma {#tools}

Android: instale um JDK 17. Depois escolha Ferramentas > Gestor do SDK Android, assinale a plataforma mais recente e, no separador Tools, Platform-Tools, Build-Tools e Emulator, e prima "Aplicar alterações".

iOS: instale o Xcode a partir da App Store e abra-o uma vez.

## 3. Preparar um dispositivo {#device}

Abra o "Gestor de dispositivos", crie um emulador Android ou um simulador iOS e inicie-o. O primeiro arranque demora alguns minutos.

Botão no IDE: **Gestor de dispositivos**

## 4. Criar a aplicação {#create}

Escolha Ficheiro > Novo > Solução e depois "Android Application" ou "iOS Application". Introduza um nome e crie a solução.

## 5. Escolher onde é executada {#target}

A lista junto ao botão Executar na barra de ferramentas tem os dispositivos, emuladores e simuladores. "Automático" escolhe um que esteja pronto.

## 6. Executar a aplicação {#run}

Prima F5. O OpenDevelop compila a aplicação, instala-a no dispositivo e inicia-a. Da primeira vez demora alguns minutos; o painel "Saída" mostra em que ponto está.

## 7. Parar num ponto de interrupção {#breakpoint}

Defina um ponto de interrupção em MainActivity.cs, no método OnCreate, ou para iOS em AppDelegate.cs, no método FinishedLaunching. Prima F5 novamente. O depurador funciona como com um programa neste computador.

## 8. Alterar a aplicação {#change}

Procure "Hello, Android!" ou "Hello, iOS!" no projeto, escreva um texto seu e prima F5.

## 9. Executar no seu próprio telemóvel {#phone}

Android: ative a depuração USB nas opções de programador do telemóvel e ligue-o.

iOS: emparelhe o iPhone ou iPad com o Mac. O projeto precisa também de uma identidade de assinatura e de um perfil de aprovisionamento.

O telemóvel aparece então na lista junto ao botão Executar.

[Mais sobre dispositivos iOS](../../../manual/ios-apps.md)

## Saber mais {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
