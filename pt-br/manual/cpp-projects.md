---
description: Abra e compile projetos C++ e C++/CLI no OpenDevelop no Windows. O que precisa ser instalado, como verificar isso e o que as mensagens de erro significam.
---

# Projetos C++

No Windows, o suplemento **C++ Binding** abre e compila projetos C++ (`.vcxproj`). Esta página diz o que precisa ser instalado para isso, como o OpenDevelop o encontra e como localizar a falha quando um projeto não carrega ou não compila.

Você precisa do OpenDevelop 6.0.0 ou mais recente e do [suplemento](extra-addins.md). Projetos C++ não podem ser abertos no macOS nem no Linux.

## Do que você precisa {#what-you-need}

| A sua solução contém | Instale com o Instalador do Visual Studio |
|---|---|
| Somente projetos C#, Visual Basic ou F# | Nada. O SDK do .NET é suficiente |
| Um projeto C++ | A carga de trabalho **Desenvolvimento para desktop com C++** |
| Um projeto C++/CLI (compilado com `/clr`) | A mesma carga de trabalho e o componente individual **C++/CLI support** para a sua versão das ferramentas de build do C++ |

Tanto o Visual Studio quanto o menor **Build Tools for Visual Studio** os têm. O OpenDevelop não os inclui. A Microsoft oferece os dois na [página de downloads](https://visualstudio.microsoft.com/downloads/), cada um com os próprios [termos de licença](https://visualstudio.microsoft.com/license-terms/). As Build Tools sozinhas bastam, mesmo para um projeto C# para .NET 11 que usa uma biblioteca C++/CLI. Para adicionar algo depois, consulte [Modificar o Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Depois escolha **Arquivo > Novo > Solução** e pesquise `C++`. Os modelos são **C++ Console Program**, **C++ Static Library** e **C++/CLI Class Library**. O novo projeto abre com o arquivo de código-fonte dele, `main.cpp` ou `MyClass.cpp`.

Os arquivos C e C++ recebem as cores do suplemento. Para conclusão de código e problemas enquanto você digita, instale também o componente individual **C++ Clang tools for Windows**, ou o LLVM: o suplemento então usa o servidor de linguagem `clangd` deles. Reinicie o OpenDevelop depois disso. Sem o `clangd`, não há conclusão de código, os erros aparecem somente depois de uma compilação, e o OpenDevelop não diz por quê.

## Como funciona {#how-it-works}

Um arquivo `.vcxproj` importa arquivos de regras que vêm apenas com as ferramentas de build do C++. Sem eles, o OpenDevelop não consegue nem ler o projeto. É por isso que ele não abre, embora você não tenha iniciado uma compilação.

| Projeto | O que o compila |
|---|---|
| Um projeto C++ | O `MSBuild.exe` das ferramentas de build do C++ |
| Um projeto .NET que faz referência a um projeto C++, direta ou indiretamente | O mesmo `MSBuild.exe`, porque a compilação também lê o projeto C++ |
| Todos os outros projetos .NET, também na mesma solução | O SDK do .NET que você escolheu em **Ferramentas > Opções > .NET SDK**, ou o MSBuild do Visual Studio se você [escolheu isso](installation.md#build-tools) |

Portanto, um projeto C# que faz referência a um projeto C++ não é necessariamente compilado com o SDK do .NET das opções. Pelo mesmo motivo, `dotnet build` falha para ele.

O OpenDevelop pergunta ao `vswhere`, um programa do Instalador do Visual Studio, quais são as instalações no seu computador. Por padrão, ele usa a mais nova que tem tudo de que precisa. Uma versão final vem antes de uma versão prévia. Você também pode selecionar uma, ou uma pasta, em **Ferramentas > Opções > .NET SDK**; consulte [Build Tools no Windows](installation.md#build-tools). O suplemento segue essa escolha com o OpenDevelop 6.0.1 ou posterior.

## Localizar a falha {#find-the-fault}

Faça essas verificações nesta ordem. Os comandos são para o PowerShell.

### 1. Há uma instalação? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Isto lista as pastas de todas as instalações. Se a lista estiver vazia, ou se `vswhere.exe` não existir, nada foi instalado com o Instalador do Visual Studio. Uma pasta copiada de outro computador não é encontrada.

### 2. Ela tem as ferramentas de build do C++? {#check-the-tools}

Coloque uma pasta da lista na primeira linha:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

As três precisam dizer `True` para pelo menos uma instalação. Se não, adicione a carga de trabalho **Desenvolvimento para desktop com C++** no Instalador do Visual Studio.

### 3. Ela tem C++/CLI? {#check-cpp-cli}

Somente para projetos compilados com `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Para outras plataformas, escreva `x86` ou `arm64` no lugar de `x64`. O caminho contém a versão das ferramentas de build do C++. Se você tiver várias versões, o arquivo é necessário para a que compila o seu projeto.

### 4. O projeto compila fora do OpenDevelop? {#build-outside}

Compile o mesmo projeto com o mesmo programa:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

A segunda linha é para um projeto C# que faz referência ao projeto C++.

- **Falha aqui também:** o problema está no projeto ou nas ferramentas instaladas. A mensagem é a mesma de qualquer outra ferramenta, portanto você pode pesquisá-la.
- **Funciona aqui, mas não no OpenDevelop:** [relate o problema](https://github.com/lextudio/OpenDevelop/issues), com o texto do painel **Saída**.

### 5. Depois de instalar algo {#after-an-installation}

Feche a solução e abra-a de novo. Se o OpenDevelop não tinha encontrado nenhuma ferramenta antes, ele as procura novamente, então você não precisa reiniciá-lo. Se ele já tinha encontrado uma instalação, continua usando essa: reinicie o OpenDevelop para usar um Visual Studio mais novo que você instalou depois, ou [selecione-o nas opções](installation.md#build-tools).

## Mensagens {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

O projeto não foi carregado. O OpenDevelop não encontrou nenhuma instalação que tenha o compilador C++, os arquivos de regras dele e o `MSBuild.exe`.

1. Instale a carga de trabalho **Desenvolvimento para desktop com C++** com o Instalador do Visual Studio.
2. Abra a solução novamente.
3. Se a mensagem voltar, faça a [primeira](#check-the-installation) e a [segunda verificação](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

As ferramentas de build do C++ estão lá, mas falta a parte para `/clr` da plataforma que você está compilando.

1. No Instalador do Visual Studio, escolha **Modificar** e depois **Componentes individuais**.
2. Pesquise `C++/CLI` e selecione o suporte para a versão das suas ferramentas de build do C++.
3. Compile novamente. Se a mensagem voltar, faça a [terceira verificação](#check-cpp-cli). Observe a versão no caminho.

### MSB4278 {#msb4278}

Isto diz que um arquivo importado não existe e parece fazer parte de um componente do Visual Studio. O SDK do .NET tentou ler um projeto C++. Você vê isso quando usa `dotnet build` em um projeto C++ ou em um projeto que faz referência a um. Use o `MSBuild.exe` como na [quarta verificação](#build-outside).

Se aparecer no próprio OpenDevelop, verifique se você tem a 6.0.0 ou mais recente.

### NETSDK1145 {#netsdk1145}

Isto diz que falta um pacote do SDK do .NET. Com um projeto C++, o motivo comum é a plataforma: sem uma, o projeto C++ conta como um projeto para Win32, e o SDK do .NET não tem esse pacote para ela. Informe a plataforma, por exemplo `-p:Platform=x64`.

O próprio OpenDevelop informa a plataforma. Se você vir a mensagem nele, ou se ela persistir com uma plataforma, procure um segundo motivo: a Microsoft diz que muitas vezes ela vem de um SDK do .NET mais novo do que o do Visual Studio, em projetos C++/CLI. A [página sobre NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) diz o que fazer.

## O que não funciona {#limits}

- Projetos C++ funcionam apenas no Windows.
- Você não pode depurar um programa C++ puro com F5. Execute-o com Ctrl+F5. Você pode depurar a [biblioteca C++ de um programa C#](debugging.md#native-code).
- Uma nova solução C++ pode abrir com uma guia que diz que ela foi criada com uma versão anterior. Não há nada para atualizar: feche a guia.
- C++/CLI é para bibliotecas. O .NET não tem suporte a programas C++/CLI.
- O editor de C# completa os tipos de uma biblioteca C++/CLI depois que você a compila pela primeira vez.

Os desenvolvedores testaram um projeto C# para .NET 11 com uma referência a um projeto C++/CLI no Windows, com as Build Tools 2026 18.11 e o SDK do .NET 11.0.100, sem o Visual Studio. Ele foi compilado, executado e parou em pontos de interrupção no código C# com F5, e o editor de C# completou os tipos da biblioteca. Versões mais antigas não foram testadas. Também compilaram um programa de console e uma biblioteca estática em Debug e Release, executaram o programa e clicaram duas vezes nos erros do compilador na **Lista de Erros**. Com o suplemento do lançamento `v6.0.0-rc12`, compilaram o programa de console em um computador sem `clangd`: as cores e a **Lista de Erros** funcionaram. O restante desta página, incluindo o próprio `clangd`, vem do código-fonte do suplemento. Eu mesmo não o testei.
