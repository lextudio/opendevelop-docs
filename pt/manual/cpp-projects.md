---
description: Abra e compile projetos C++ e C++/CLI no OpenDevelop em Windows. O que tem de estar instalado, como verificá-lo e o que significam as mensagens de erro.
---

# Projetos C++

Em Windows, o suplemento **C++ Binding** abre e compila projetos C++ (`.vcxproj`). Esta página diz o que tem de estar instalado para isso, como o OpenDevelop o encontra e como descobrir a falha quando um projeto não se carrega ou não compila.

Precisa do OpenDevelop 6.0.0 ou posterior e do [suplemento](extra-addins.md). Não é possível abrir projetos C++ em macOS e Linux.

## O que precisa {#what-you-need}

| A sua solução contém | Instalar com o Visual Studio Installer |
|---|---|
| Apenas projetos C#, Visual Basic ou F# | Nada. O SDK .NET basta |
| Um projeto C++ | A carga de trabalho **Desktop development with C++** |
| Um projeto C++/CLI (compilado com `/clr`) | A mesma carga de trabalho e o componente individual **C++/CLI support** para a sua versão das ferramentas de compilação C++ |

Tanto o Visual Studio como o mais pequeno **Build Tools for Visual Studio** as têm. O OpenDevelop não as inclui. A Microsoft disponibiliza ambos na sua [página de transferências](https://visualstudio.microsoft.com/downloads/), cada um com os seus [termos de licença](https://visualstudio.microsoft.com/license-terms/). As Build Tools sozinhas bastam, também para um projeto C# para .NET 11 que utilize uma biblioteca C++/CLI. Para acrescentar algo mais tarde, consulte [Modificar o Visual Studio](https://learn.microsoft.com/visualstudio/install/modify-visual-studio).

Depois escolha **Ficheiro > Novo > Solução** e procure `C++`. Os modelos são **Programa de consola C++**, **Biblioteca estática C++** e **Biblioteca de classes C++/CLI**. O novo projeto abre-se com o respetivo ficheiro de código-fonte, `main.cpp` ou `MyClass.cpp`.

Os ficheiros C e C++ recebem as cores do suplemento. Para conclusão e problemas enquanto escreve, instale também o componente individual **C++ Clang tools for Windows**, ou o LLVM: o suplemento utiliza então o respetivo servidor de linguagem `clangd`. Reinicie o OpenDevelop depois disso. Sem o `clangd`, não há conclusão, os erros só aparecem após uma compilação, e o OpenDevelop não diz porquê.

## Como funciona {#how-it-works}

Um ficheiro `.vcxproj` importa ficheiros de regras que só vêm com as ferramentas de compilação C++. Sem elas, o OpenDevelop nem sequer consegue ler o projeto. É por isso que não se abre, mesmo sem ter iniciado uma compilação.

| Projeto | O que o compila |
|---|---|
| Um projeto C++ | O `MSBuild.exe` das ferramentas de compilação C++ |
| Um projeto .NET que faz referência a um projeto C++, diretamente ou através de outros | O mesmo `MSBuild.exe`, porque a compilação também lê o projeto C++ |
| Todos os outros projetos .NET, também na mesma solução | O SDK .NET que escolheu em **Ferramentas > Opções > SDK .NET**, ou o MSBuild do Visual Studio, se [o escolheu](installation.md#build-tools) |

Assim, um projeto C# que faça referência a um projeto C++ não é necessariamente compilado com o SDK .NET das opções. Pela mesma razão, o `dotnet build` falha com ele.

O OpenDevelop pergunta ao `vswhere`, um programa do Visual Studio Installer, quais são as instalações no seu computador. Por predefinição, escolhe a mais recente que tenha tudo o que é preciso. Uma versão final tem prioridade sobre uma pré-visualização. Também pode selecionar uma, ou uma pasta, em **Ferramentas > Opções > SDK .NET**, consulte [Ferramentas de compilação em Windows](installation.md#build-tools). O suplemento segue esta escolha com o OpenDevelop 6.0.1 ou posterior.

## Encontrar a falha {#find-the-fault}

Faça estas verificações por esta ordem. Os comandos são para o PowerShell.

### 1. Existe uma instalação? {#check-the-installation}

```powershell
& "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe" -all -prerelease -products * -property installationPath
```

Isto apresenta as pastas de todas as instalações. Se a lista estiver vazia, ou se o `vswhere.exe` não existir, nada foi instalado com o Visual Studio Installer. Uma pasta copiada de outro computador não é encontrada.

### 2. Tem as ferramentas de compilação C++? {#check-the-tools}

Coloque uma pasta da lista na primeira linha:

```powershell
$vs = "C:\Program Files\Microsoft Visual Studio\..."
Test-Path "$vs\VC\Tools\MSVC"
Test-Path "$vs\MSBuild\Microsoft\VC\v*\Microsoft.Cpp.Default.props"
Test-Path "$vs\MSBuild\Current\Bin\MSBuild.exe"
```

As três têm de dizer `True` para pelo menos uma instalação. Caso contrário, adicione a carga de trabalho **Desktop development with C++** no Visual Studio Installer.

### 3. Tem C++/CLI? {#check-cpp-cli}

Apenas para projetos compilados com `/clr`:

```powershell
Get-ChildItem "$vs\VC\Tools\MSVC\*\lib\x64\msvcmrt.lib"
```

Para outras plataformas, escreva `x86` ou `arm64` em vez de `x64`. O caminho contém a versão das ferramentas de compilação C++. Se tiver várias versões, o ficheiro é necessário para a que compila o seu projeto.

### 4. O projeto compila fora do OpenDevelop? {#build-outside}

Compile o mesmo projeto com o mesmo programa:

```powershell
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyLibrary.vcxproj -p:Configuration=Debug -p:Platform=x64
& "$vs\MSBuild\Current\Bin\MSBuild.exe" MyApp.csproj -restore -p:Configuration=Debug -p:Platform=x64
```

A segunda linha é para um projeto C# que faça referência ao projeto C++.

- **Também falha aqui:** a falha está no projeto ou nas ferramentas instaladas. A mensagem é a mesma que em qualquer outra ferramenta, pelo que a pode procurar.
- **Funciona aqui, mas não no OpenDevelop:** por favor [comunique-o](https://github.com/lextudio/OpenDevelop/issues), com o texto do painel **Saída**.

### 5. Depois de ter instalado algo {#after-an-installation}

Feche a solução e abra-a novamente. Se o OpenDevelop não tinha encontrado ferramentas, procura-as novamente, pelo que não precisa de o reiniciar. Se já tinha encontrado uma instalação, continua a utilizá-la: reinicie o OpenDevelop para utilizar um Visual Studio mais recente que instalou depois, ou [selecione-o nas opções](installation.md#build-tools).

## Mensagens {#messages}

### "C++ projects need the C++ build tools, which were not found" {#build-tools-not-found}

O projeto não foi carregado. O OpenDevelop não encontrou nenhuma instalação com o compilador C++, os respetivos ficheiros de regras e o `MSBuild.exe`.

1. Instale a carga de trabalho **Desktop development with C++** com o Visual Studio Installer.
2. Abra novamente a solução.
3. Se a mensagem voltar a aparecer, faça a [primeira](#check-the-installation) e a [segunda verificação](#check-the-tools).

### "The project uses C++/CLI, whose support was not found" {#cli-support-not-found}

As ferramentas de compilação C++ estão presentes, mas falta a parte para `/clr` da plataforma que compila.

1. No Visual Studio Installer, escolha **Modify** e depois **Individual components**.
2. Procure `C++/CLI` e selecione o suporte para a versão das suas ferramentas de compilação C++.
3. Compile novamente. Se a mensagem voltar a aparecer, faça a [terceira verificação](#check-cpp-cli). Repare na versão no caminho.

### MSB4278 {#msb4278}

Isto diz que um ficheiro importado não existe e parece fazer parte de um componente do Visual Studio. O SDK .NET tentou ler um projeto C++. Vê isto quando utiliza o `dotnet build` num projeto C++, ou num projeto que faça referência a um. Utilize o `MSBuild.exe` como na [quarta verificação](#build-outside).

Se aparecer no próprio OpenDevelop, verifique que tem a 6.0.0 ou posterior.

### NETSDK1145 {#netsdk1145}

Isto diz que falta um pacote do SDK .NET. Com um projeto C++, a razão habitual é a plataforma: sem uma, o projeto C++ conta como um projeto para Win32, e o SDK .NET não tem um pacote desses para ele. Indique a plataforma, por exemplo `-p:Platform=x64`.

O OpenDevelop indica ele próprio a plataforma. Se vir a mensagem aí, ou se persistir com uma plataforma, procure uma segunda razão: a Microsoft diz que muitas vezes resulta de um SDK .NET mais recente do que o do Visual Studio, em projetos C++/CLI. A respetiva [página sobre o NETSDK1145](https://learn.microsoft.com/dotnet/core/tools/sdk-errors/netsdk1145) diz o que fazer.

## O que não funciona {#limits}

- Os projetos C++ só funcionam em Windows.
- Não pode depurar um programa C++ simples com F5. Execute-o com Ctrl+F5. Pode depurar a [biblioteca C++ de um programa C#](debugging.md#native-code).
- Uma nova solução C++ pode abrir-se com um separador que diz que foi criada com uma versão anterior. Não há nada para atualizar: feche o separador.
- O C++/CLI destina-se a bibliotecas. O .NET não suporta programas C++/CLI.
- O editor de C# completa os tipos de uma biblioteca C++/CLI depois de a ter compilado pela primeira vez.

Os programadores experimentaram um projeto C# para .NET 11 com uma referência a um projeto C++/CLI em Windows, com as Build Tools 2026 18.11 e o SDK .NET 11.0.100, sem o Visual Studio. Compilou, executou e parou em pontos de interrupção no código C# com F5, e o editor de C# completou os tipos da biblioteca. Versões mais antigas não foram experimentadas. Compilaram também um programa de consola e uma biblioteca estática em Debug e Release, executaram o programa e fizeram duplo clique em erros do compilador na **Lista de erros**. Com o suplemento da versão `v6.0.0-rc12`, compilaram o programa de consola num computador sem `clangd`: as cores e a **Lista de erros** funcionaram. O resto desta página, incluindo o próprio `clangd`, vem do código-fonte do suplemento. Não o experimentei.
