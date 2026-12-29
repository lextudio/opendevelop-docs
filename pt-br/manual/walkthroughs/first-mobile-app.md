<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Seu primeiro aplicativo móvel

Prepare as ferramentas para Android ou iOS e depois compile, execute e depure um aplicativo.

Este é o guia passo a passo **Seu primeiro aplicativo móvel** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Instale a carga de trabalho do .NET {#workload}

Abra o painel "Terminal" e execute esta linha para Android:

```bash
dotnet workload install android
```

Para iOS você precisa de um Mac e desta linha:

```bash
dotnet workload install ios
```

Se o comando pedir direitos de administrador, coloque sudo antes dele no macOS e no Linux, ou execute-o como administrador no Windows.

## 2. Instale as ferramentas da plataforma {#tools}

Android: instale um JDK 17. Depois escolha Ferramentas > Gerenciador do SDK do Android, marque a plataforma mais recente e, na guia Tools, Platform-Tools, Build-Tools e Emulator, e pressione "Aplicar Alterações".

iOS: instale o Xcode pela App Store e abra-o uma vez.

## 3. Prepare um dispositivo {#device}

Abra o "Gerenciador de Dispositivos", crie um emulador Android ou um simulador iOS e inicie-o. A primeira inicialização leva alguns minutos.

Botão no IDE: **Gerenciador de Dispositivos**

## 4. Crie o aplicativo {#create}

Escolha Arquivo > Novo > Solução e depois "Android Application" ou "iOS Application". Digite um nome e crie a solução.

## 5. Escolha onde executar {#target}

A lista ao lado do botão Executar na barra de ferramentas tem os dispositivos, emuladores e simuladores. "Automático" escolhe um que esteja pronto.

## 6. Execute o aplicativo {#run}

Pressione F5. O OpenDevelop compila o aplicativo, instala-o no dispositivo e o inicia. Na primeira vez leva alguns minutos; o painel "Saída" mostra em que ponto está.

## 7. Pare em um ponto de interrupção {#breakpoint}

Defina um ponto de interrupção em MainActivity.cs, no método OnCreate, ou para iOS em AppDelegate.cs, no método FinishedLaunching. Pressione F5 novamente. O depurador funciona como com um programa neste computador.

## 8. Altere o aplicativo {#change}

Procure "Hello, Android!" ou "Hello, iOS!" no projeto, escreva um texto seu e pressione F5.

## 9. Execute no seu próprio celular {#phone}

Android: ative a depuração USB nas opções do desenvolvedor do celular e conecte-o.

iOS: emparelhe o iPhone ou iPad com o Mac. O projeto também precisa de uma identidade de assinatura e de um perfil de provisionamento.

O celular aparece então na lista ao lado do botão Executar.

[Mais sobre dispositivos iOS](../../../manual/ios-apps.md)

## Saiba mais {#read-more}

- [Android apps: build and run in the emulator](../../../manual/android-apps.md)
- [Android SDK and emulators](../../../manual/android.md)
