---
description: Crie, compile e execute seu primeiro aplicativo de console em C# no OpenDevelop, e abra um projeto que você já tem.
---

# Seu primeiro projeto

Esta página cria um aplicativo de console, compila-o e o executa.

Ela trata da versão que você instala. A [versão Web](web.md) executa menos tipos de projeto e tem [etapas próprias](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Abrir um projeto que você já tem](walkthroughs/open-existing-project.md), [Aprender C#](walkthroughs/learn-csharp.md), [Seu primeiro programa de console](walkthroughs/first-console-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Criar o projeto {#create-the-project}

1. Escolha **Arquivo > Novo > Solução**. A janela Novo Projeto é aberta. Pode levar um momento até que a lista de modelos seja
   preenchida.
2. Digite `console` na caixa de pesquisa, selecione **Aplicativo do Console** (Console App) e escolha **Avançar**. Os modelos vêm do SDK do .NET, então
   os modelos que você instalou com `dotnet new install` também estão na lista.
3. Digite o nome do projeto, `HelloWorld`, e escolha um local. A solução recebe o mesmo nome, a menos que você o altere.
4. Deixe **Criar diretório para a solução** selecionado e escolha **Criar**.

O OpenDevelop cria um arquivo de solução, `HelloWorld.slnx`, e uma pasta para o projeto, e abre a solução. O painel
**Projetos** mostra o conteúdo dela, e `Program.cs` é aberto no editor. Se isso não acontecer, clique duas vezes nele nesse painel; não testei esta etapa na versão final.

![A nova solução no painel Projetos e Program.cs no editor](../../manual/images/first-project.png)

Um modelo pode ter opções próprias, como a estrutura de destino. Elas ficam na segunda etapa da
janela, ao lado do nome. [Tipos de projeto e linguagens](templates.md) descreve as duas etapas.

## Compilar e executar {#build-and-run}

1. Escolha **Compilar > Compilar Solução** ou pressione Ctrl+Shift+B (Cmd+Shift+B no macOS). O painel **Saída** mostra o que a compilação faz. Se ela encontrar erros no código, o painel **Lista de Erros** os lista; clique duas vezes em um deles para ir até ele.
2. Escolha **Depurar > Executar sem depuração** ou pressione Ctrl+F5 (Alt+F5 no macOS). O programa é iniciado.
3. Pressione F5 para executá-lo no depurador. [Depuração](debugging.md) mostra o que você pode fazer ali.

## Abrir um projeto que você já tem {#open-a-project-you-already-have}

Escolha **Arquivo > Abrir > Projeto/Solução** e selecione uma solução ou um arquivo de projeto.
Os projetos precisam ser [no estilo SDK](projects.md#sdk-style); converta antes os mais antigos.

Se a pasta for nova para o OpenDevelop, ele primeiro pergunta se você confia nela. Compilar um projeto, abrir um designer ou executar um
analisador pode executar código dessa pasta, portanto escolha **Confiar na Pasta** somente se souber de onde ela veio. Caso contrário, escolha
**Modo Restrito**: você pode ler e editar os arquivos, com cores básicas, mas não compilar, executar, depurar nem testar.

**Ferramentas > Confiança do Workspace** mostra as pastas em que você confia e permite confiar na pasta aberta ou retirar a confiança.

Uma solução que você cria no OpenDevelop é confiável: criei um projeto de console e o compilei em seguida.

## Adicionar à solução {#add-to-the-solution}

- Um arquivo ou uma pasta nova: clique com o botão direito no projeto no painel **Projetos** e use o menu **Adicionar** dele.
- Outro projeto: clique com o botão direito na solução e escolha **Adicionar**.
- Um pacote NuGet: escolha **Projeto > Gerenciar Pacotes**.

Se a solução tiver vários projetos que podem ser executados, selecione no painel **Projetos** aquele que deve iniciar e escolha
**Projeto > Definir como projeto de inicialização**.
