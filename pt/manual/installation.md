---
description: Transfira e instale o OpenDevelop em Windows, macOS ou Ubuntu, e escolha o runtime e o SDK .NET de que precisa.
---

# Instalar o OpenDevelop

Para experimentar o OpenDevelop sem instalar nada, abra a [versão Web](web.md) no Chrome ou no Edge. É uma pré-visualização e não é tão estável como a versão que se instala.

## O que é necessário {#what-you-need}

- Um computador com Windows, macOS ou Ubuntu. Consulte [Sistemas suportados](#supported-systems). As versões para [tablets Android](../features/mobile-and-web.md#on-an-android-tablet) e para o [iPad](../features/mobile-and-web.md#on-the-ipad) chegam em breve.
- O [runtime .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), que executa o próprio OpenDevelop.
- Um SDK .NET, que compila os seus projetos. O instalador do SDK inclui o runtime correspondente, por isso o SDK .NET 11 abrange ambos. Os novos projetos têm como destino o .NET 10 se o respetivo runtime também estiver instalado e, caso contrário, a versão mais recente que tiver.
- Para projetos que já tem: têm de ser [do estilo SDK](projects.md#sdk-style). Os ficheiros de projeto mais antigos não são suportados.

## Sistemas suportados {#supported-systems}

| Sistema | Processador | Suporte |
|---|---|---|
| Windows | x64, ARM64 | Oficial |
| macOS | Apple silicon | Oficial |
| Ubuntu 26.04 ou mais recente | x64, ARM64 | Oficial |
| Outras distribuições de Linux | x64, ARM64 | Melhor esforço |

**Oficial** significa que compilamos e testamos o OpenDevelop para este sistema e que trabalhamos nas falhas que nele ocorrem.

**Melhor esforço** significa que o OpenDevelop pode funcionar nesse sistema, mas não o testamos. A distribuição precisa da glibc 2.43 ou mais recente. Pode comunicar uma falha, mas não prometemos uma correção. Se a falha também ocorrer no Ubuntu, indique-o na comunicação.

O que este manual diz sobre o IDE em Linux aplica-se ao Ubuntu.

## Transferir e iniciar {#download-and-start}

Transfira o ficheiro para o seu sistema a partir da [página de versões](https://github.com/lextudio/OpenDevelop/releases) e leia os problemas conhecidos nas notas de versão.

**Windows.** Extraia `OpenDevelop-win.7z`. O Windows 11 abre ficheiros `.7z` sem ajuda; as versões mais antigas precisam do 7-Zip. Execute `OpenDevelop.exe`, ou `OpenDevelopARM64.exe` numa máquina ARM64.

As versões também incluem `OpenDevelop-setup.exe` para o Windows 11. Este transfere o OpenDevelop, pede uma pasta e instala-o nela. Utiliza a versão mais recente. Uma pasta no seu perfil de utilizador não exige direitos de administrador. O programa de instalação não instala o .NET: avisa quando falta o runtime. Se o IDE não arrancar, consulte [Iniciar o OpenDevelop em Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md).

**macOS.** Abra `OpenDevelop-macos.dmg` e copie o OpenDevelop para a pasta Aplicações. Da primeira vez, o macOS pergunta se deve abrir um programa da Internet: escolha **Abrir**. A partir da versão 6.0.0, o OpenDevelop está assinado e a Apple verificou-o.

Se o macOS se recusar a abrir uma versão mais antiga, remova a marca de quarentena e inicie-a de novo:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu e outras distribuições de Linux.** Extraia `OpenDevelop-linux-x64.tar.xz` ou `OpenDevelop-linux-arm64.tar.xz` e execute o ficheiro `OpenDevelop` que está lá dentro. Se não arrancar, consulte [Iniciar o OpenDevelop em Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) para saber de que bibliotecas precisa.

A partir da versão 6.0.1, o script de arranque `OpenDevelop` também encontra um SDK do .NET que não esteja no seu `PATH`, por exemplo em `~/.dotnet`. Se não encontrar nenhum runtime do .NET 11, indica o que instalar.

As caixas de diálogo que abrem ou guardam ficheiros e pastas utilizam `zenity` ou `kdialog`. Se nenhum deles estiver instalado, essas caixas de diálogo não aparecem. No Ubuntu, instale um com `sudo apt install zenity`.

## Escolher o SDK .NET {#choose-the-net-sdk}

O OpenDevelop compila, depura e testa os seus projetos com o SDK selecionado em **Ferramentas > Opções > Geral > .NET SDK**. A predefinição é o SDK que está instalado para todo o sistema.

A página lista os SDKs que o OpenDevelop encontra, até ao SDK .NET 11. Para utilizar outro, como um SDK mais recente ou um que extraiu para uma pasta, escolha **Adicionar caminho personalizado...**.

### Ferramentas de compilação no Windows {#build-tools}

No Windows, a mesma página tem o grupo **Ferramentas de compilação**. Indica que programa compila os seus projetos .NET:

- **Compilar projetos .NET com a CLI .NET**, a predefinição.
- **Compilar projetos .NET com o MSBuild do Visual Studio**. Restaurar, Compilar, Recompilar, Limpar e Publicar passam a ser executados com esse programa, com o SDK escolhido acima. A publicação não foi experimentada com esta opção.

Abaixo, escolhe o Visual Studio ou as Build Tools a usar: **Automático**, que usa o mais recente, um da lista ou uma pasta que selecionar. Os [projetos C++](cpp-projects.md), e os projetos que referenciam um, precisam sempre dele, independentemente da escolha acima. Se o que selecionou já não existir, aparece uma mensagem. O OpenDevelop não usa outro em substituição. A alteração aplica-se de imediato, sem reiniciar.

Com o MSBuild, tenha em atenção o seguinte:

- Os projetos F# precisam do compilador F#, que se adiciona com o Visual Studio Installer. Sem ele, use a CLI .NET.
- Se o Visual Studio for demasiado antigo para o SDK escolhido, o OpenDevelop usa, na mesma pasta, o SDK anterior mais recente que esse Visual Studio consiga usar e que seja suficientemente novo para os seus projetos. Se não houver nenhum, ou se o `global.json` fixar o SDK, uma mensagem indica-o. Este caso não foi experimentado.
- Um projeto que usa o OpenAvalon precisa da versão do OpenAvalon incluída no OpenDevelop 6.0.1, ou de uma posterior. As versões mais antigas não compilam com o MSBuild.
- Um projeto com recursos num segundo idioma pode parar com `MSB3086`. Consulte [Resolução de problemas](troubleshooting.md#al-exe).

## Atualizações {#updates}

**Ajuda > Procurar atualizações** procura uma versão mais recente. Para atualizar, transfira a nova versão e substitua a antiga. As suas definições são guardadas numa pasta da sua conta de utilizador e não na pasta do programa.

::: tip Se tiver uma versão candidata da 6.0.0
**Procurar atualizações** oferece a versão mais recente na RC9 e posteriores. Na RC8 e anteriores, indica que tem a versão mais recente: transfira-a por si próprio a partir da [página de versões](https://github.com/lextudio/OpenDevelop/releases).
:::

Se instalou o OpenDevelop em Windows com `OpenDevelop-setup.exe`, execute-o de novo para atualizar. Pode remover o OpenDevelop em **Definições > Aplicações** do Windows.

## Língua do IDE {#language-of-the-ide}

Escolha a língua dos menus e das janelas em **Ferramentas > Opções > Geral > Idioma da interface**. Além do inglês, há 21: alemão, checo, chinês (simplificado e tradicional), coreano, espanhol (Espanha e México), finlandês, francês, húngaro, italiano, japonês, neerlandês, norueguês, polaco, português (Portugal e Brasil), romeno, russo, sueco e turco.

A partir do OpenDevelop 6.0.2, também pode usar o botão de idioma na extremidade direita da linha de menus, à esquerda de **Iniciar sessão** ou da sua conta GitHub. Apresenta os idiomas pelos próprios nomes, com uma marca de verificação no atual, e a escolha aplica-se de imediato. O botão destina-se ao rato. Com o teclado, utilize a página de opções.

Muitos textos são traduções de IA que nenhum falante nativo leu ainda. Diga-nos o que está errado na [issue da sua língua](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

A seguir: [O seu primeiro projeto](first-project.md).
