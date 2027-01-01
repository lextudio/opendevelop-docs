---
description: Baixe e instale o OpenDevelop no Windows, no macOS ou no Ubuntu, e escolha o runtime e o SDK do .NET de que ele precisa.
---

# Instalar o OpenDevelop

Para experimentar o OpenDevelop sem instalar nada, abra a [versão Web](web.md) no Chrome ou no Edge. Ela é uma versão prévia e
não é tão estável quanto a versão que você instala.

## Do que você precisa {#what-you-need}

- Um computador com Windows, macOS ou Ubuntu. Consulte [Sistemas com suporte](#supported-systems). As versões para [tablets Android](../features/mobile-and-web.md#on-an-android-tablet) e [iPad](../features/mobile-and-web.md#on-the-ipad) chegam em breve.
- O [runtime do .NET 11](https://dotnet.microsoft.com/download/dotnet/11.0), que executa o próprio OpenDevelop.
- Um SDK do .NET, que compila seus projetos. O instalador do SDK inclui o runtime correspondente, então o SDK do .NET 11 atende aos dois.
  Os projetos novos têm como destino o .NET 10 se o runtime dele também estiver instalado e, caso contrário, a versão mais recente que você tiver.
- Para os projetos que você já tem: eles precisam ser [no estilo SDK](projects.md#sdk-style). Arquivos de projeto mais antigos não têm suporte.

## Sistemas com suporte {#supported-systems}

| Sistema | Processador | Suporte |
|---|---|---|
| Windows | x64, ARM64 | Oficial |
| macOS | Apple silicon | Oficial |
| Ubuntu 26.04 ou mais recente | x64, ARM64 | Oficial |
| Outras distribuições Linux | x64, ARM64 | O melhor possível, sem garantia |

**Oficial** significa que compilamos e testamos o OpenDevelop para este sistema e trabalhamos nas falhas que ocorrem nele.

**O melhor possível, sem garantia** significa que o OpenDevelop pode funcionar ali, mas não o testamos. A distribuição precisa do glibc 2.43 ou mais recente. Você pode
relatar uma falha, mas não prometemos uma correção. Se a falha também ocorrer no Ubuntu, diga isso no relato.

O que este manual diz sobre o IDE no Linux se aplica ao Ubuntu.

## Baixar e iniciar {#download-and-start}

Baixe o arquivo para o seu sistema na [página de lançamentos](https://github.com/lextudio/OpenDevelop/releases) e leia os
problemas conhecidos nas notas de versão.

**Windows.** Extraia `OpenDevelop-win.7z`. O Windows 11 abre arquivos `.7z` sozinho; versões mais antigas precisam do 7-Zip. Execute
`OpenDevelop.exe`, ou `OpenDevelopARM64.exe` em um computador ARM64.

Os lançamentos também têm o `OpenDevelop-setup.exe` para o Windows 11. Ele baixa o
OpenDevelop, pede uma pasta e o instala nela. Ele usa o lançamento mais recente. Uma pasta no seu perfil de usuário não precisa de direitos de administrador. O instalador não instala o .NET: ele avisa
quando o runtime está faltando. Consulte
[Iniciar o OpenDevelop no Windows](https://github.com/lextudio/OpenDevelop/blob/master/WINDOWS.md) (em inglês) se o IDE não iniciar.

**macOS.** Abra `OpenDevelop-macos.dmg` e copie o OpenDevelop para a pasta Aplicativos. Na primeira vez, o macOS pergunta se deve abrir um programa da Internet: escolha **Abrir**. A partir da versão 6.0.0, o OpenDevelop é assinado e a Apple o verificou.

Se o macOS se recusar a abrir uma versão mais antiga, remova a marca de quarentena e inicie-a de novo:

```bash
xattr -d com.apple.quarantine /Applications/OpenDevelop.app
```

**Ubuntu e outras distribuições Linux.** Extraia `OpenDevelop-linux-x64.tar.xz` ou `OpenDevelop-linux-arm64.tar.xz` e execute o arquivo `OpenDevelop` que está dentro.
Se ele não iniciar, consulte [Iniciar o OpenDevelop no Linux](https://github.com/lextudio/OpenDevelop/blob/master/LINUX.md) (em inglês) para ver
as bibliotecas de que ele precisa.

A partir da versão 6.0.1, o script de inicialização `OpenDevelop` também encontra um SDK do .NET que não está no seu `PATH`, por exemplo em `~/.dotnet`. Se não encontrar nenhum runtime do .NET 11, ele informa o que instalar.

As caixas de diálogo que abrem ou salvam arquivos e pastas usam `zenity` ou `kdialog`. Se nenhum dos dois estiver instalado, essas caixas de diálogo não aparecem.
No Ubuntu, instale um deles com `sudo apt install zenity`.

## Escolher o SDK do .NET {#choose-the-net-sdk}

O OpenDevelop compila, depura e testa seus projetos com o SDK selecionado em **Ferramentas > Opções > Geral > .NET SDK**. O
padrão é o SDK instalado para todo o sistema.

A página lista os SDKs que o OpenDevelop encontra, até o SDK do .NET 11. Para usar outro, como um SDK mais recente ou um que você
extraiu em uma pasta, escolha **Adicionar Caminho Personalizado...**.

### Ferramentas de build no Windows {#build-tools}

No Windows, a mesma página tem o grupo **Ferramentas de Build**. Ele indica qual programa compila seus projetos .NET:

- **Compilar projetos .NET com a CLI do .NET**, o padrão.
- **Compilar projetos .NET com o MSBuild do Visual Studio**. Restaurar, Compilar, Recompilar, Limpar e Publicar passam a ser executados com esse programa, com o SDK escolhido acima. A publicação não foi testada com essa opção.

Abaixo, você escolhe o Visual Studio ou Build Tools a usar: **Automático**, que usa o mais recente, um da lista ou uma pasta que você selecionar. [Projetos C++](cpp-projects.md), e projetos que referenciam um, sempre precisam dele, independentemente da escolha acima. Se o que você selecionou não existir mais, aparece uma mensagem. O OpenDevelop não usa outro no lugar. A mudança vale imediatamente, sem reiniciar.

Com o MSBuild, observe o seguinte:

- Projetos F# precisam do compilador F#, que você adiciona com o Visual Studio Installer. Sem ele, use a CLI do .NET.
- Se o Visual Studio for antigo demais para o SDK escolhido, o OpenDevelop usa, na mesma pasta, o SDK anterior mais recente que esse Visual Studio consiga usar e que seja novo o bastante para seus projetos. Se não houver nenhum, ou se o `global.json` fixar o SDK, uma mensagem informa isso. Esse caso não foi testado.
- Um projeto que usa o OpenAvalon precisa da versão do OpenAvalon que vem com o OpenDevelop 6.0.1, ou uma posterior. Versões mais antigas não compilam com o MSBuild.
- Um projeto com recursos em um segundo idioma pode parar com `MSB3086`. Veja [Solução de problemas](troubleshooting.md#al-exe).

## Atualizações {#updates}

**Ajuda > Verificar Atualizações** procura um lançamento mais recente. Para atualizar, baixe a nova versão e substitua a antiga. Suas
configurações ficam em uma pasta da sua conta de usuário, não na pasta do programa.

::: tip Se você tem uma versão release candidate da 6.0.0
**Verificar Atualizações** oferece a versão mais recente na RC9 e posteriores. Na RC8 e anteriores, ele diz que você tem a versão mais recente: baixe-a você mesmo na [página de lançamentos](https://github.com/lextudio/OpenDevelop/releases).
:::

Se você instalou o OpenDevelop no Windows com o `OpenDevelop-setup.exe`, execute-o de novo para atualizar. Você pode remover o OpenDevelop em
**Configurações > Aplicativos** do Windows.

## Idioma do IDE {#language-of-the-ide}

Escolha o idioma dos menus e das janelas em **Ferramentas > Opções > Geral > Idioma da Interface com o Usuário**. Além do inglês, há 21:
chinês (simplificado e tradicional), tcheco, holandês, finlandês, francês, alemão, húngaro, italiano, japonês, coreano, norueguês,
polonês, português (Portugal e Brasil), romeno, russo, espanhol (Espanha e México), sueco e turco.

A partir do OpenDevelop 6.0.2, você também pode usar o botão de idioma na extremidade direita da linha de menus, à esquerda de **Entrar** ou da sua conta do GitHub. Ele lista os idiomas pelos próprios nomes, com uma marca de seleção no atual, e a escolha é aplicada na hora. O botão é para o mouse. Com o teclado, use a página de opções.

Muitos textos são traduções feitas por IA que
nenhum falante nativo leu ainda. Diga-nos o que está errado na
[issue do seu idioma](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22).

A seguir: [Seu primeiro projeto](first-project.md).
