---
title: 'Depurar aplicativos .NET para Android e iOS em um IDE gratuito'
description: Compile e depure aplicativos .NET para Android e iOS em um emulador ou no simulador do iOS com o OpenDevelop, um IDE gratuito e de código aberto.
---

# Aplicativos para Android e iOS

O OpenDevelop compila aplicativos .NET para Android e iOS, os inicia em um emulador ou simulador e anexa o depurador. Para usar o próprio IDE em um tablet, consulte [Em tablets Android e no navegador](mobile-and-web.md).

![Um aplicativo .NET no emulador do Android](../../manual/images/android-hello.png)

## O que você pode fazer {#what-you-can-do}

- Escolha um emulador, um simulador ou um dispositivo conectado e pressione F5.
- Instale plataformas Android com o **Gerenciador do SDK do Android** e crie emuladores com o **Gerenciador de Dispositivos**.
- Pare em pontos de interrupção no aplicativo.
- Depure o aplicativo e o servidor dele juntos como [vários projetos de inicialização](../manual/several-projects.md).

## Do que você precisa {#what-you-need}

| Aplicativo | Sistema | Ferramentas |
|---|---|---|
| Android | O sistema testado foi o macOS | A carga de trabalho .NET Android, o SDK do Android e o JDK 17 |
| iOS | Um Mac | O Xcode e a carga de trabalho .NET iOS |

Comece pelo guia passo a passo para [Android](../manual/android-apps.md) ou [iOS](../manual/ios-apps.md). Cada página termina com o que foi testado. Na versão de desenvolvimento, dispositivos iOS podem ser depurados por USB ou Wi-Fi, o que foi testado em um iPad. Outros dispositivos reais tiveram poucos testes até agora.
