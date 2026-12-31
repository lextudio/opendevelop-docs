---
description: Crie, compile e execute a sua primeira aplicação de consola C# no OpenDevelop, e abra um projeto que já tem.
---

# O seu primeiro projeto

Nesta página cria uma aplicação de consola, compila-a e executa-a.

Trata-se da versão que instala. A [versão Web](web.md) executa menos tipos de projetos e tem [passos próprios](web.md#make-a-project).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Abrir um projeto que já tem](walkthroughs/open-existing-project.md), [Aprender C#](walkthroughs/learn-csharp.md), [O seu primeiro programa de consola](walkthroughs/first-console-program.md), [Aprender Visual Basic](walkthroughs/learn-visual-basic.md).
<!-- /walkthroughs -->

## Criar o projeto {#create-the-project}

1. Escolha **Ficheiro > Novo > Solução**. Abre-se a janela Novo projeto. Pode demorar um momento até a lista de modelos ficar preenchida.
2. Escreva `console` na caixa de pesquisa, selecione **Console App** e escolha **Seguinte**. Os modelos vêm do SDK .NET, por isso os modelos que instalou com `dotnet new install` também estão na lista.
3. Introduza o nome do projeto `HelloWorld` e escolha uma localização. A solução recebe o mesmo nome, a não ser que o altere.
4. Deixe **Criar diretório para a solução** selecionada e escolha **Criar**.

O OpenDevelop cria um ficheiro de solução, `HelloWorld.slnx`, e uma pasta para o projeto, e abre a solução. O painel **Projetos** mostra o conteúdo, e `Program.cs` abre-se no editor. Se tal não acontecer, faça duplo clique nele no painel; não experimentei este passo na versão final.

![A nova solução no painel Projetos e Program.cs no editor](../../manual/images/first-project.png)

Um modelo pode ter opções próprias, como a framework de destino. Estão no segundo passo da janela, junto do nome. [Tipos de projeto e linguagens](templates.md) descreve ambos os passos.

## Compilar e executar {#build-and-run}

1. Escolha **Compilar > Compilar solução**, ou prima Ctrl+Shift+B (Cmd+Shift+B no macOS). O painel **Saída** mostra o que a compilação faz. Se esta encontrar erros no código, o painel **Lista de erros** apresenta-os; faça duplo clique num para ir para ele.
2. Escolha **Depurar > Executar sem depurador**, ou prima Ctrl+F5 (Alt+F5 no macOS). O programa arranca.
3. Prima F5 para o executar antes no depurador. [Depuração](debugging.md) mostra o que pode fazer aí.

## Abrir um projeto que já tem {#open-a-project-you-already-have}

Escolha **Ficheiro > Abrir > Projeto/Solução** e selecione uma solução ou um ficheiro de projeto. Os projetos têm de ser [do estilo SDK](projects.md#sdk-style); converta primeiro os mais antigos.

Se a pasta for nova para o OpenDevelop, este pergunta primeiro se confia nela. Compilar um projeto, abrir um designer ou executar um analisador pode executar código dessa pasta, por isso escolha **Confiar na pasta** apenas se souber de onde ela veio. Caso contrário, escolha **Modo restrito**: pode ler e editar os ficheiros, com coloração básica, mas não compilar, executar, depurar nem testar.

**Ferramentas > Confiança na área de trabalho** mostra as pastas em que confia e permite confiar na pasta aberta ou retirar a confiança.

Uma solução que cria no OpenDevelop é de confiança: criei um projeto de consola e compilei-o de imediato.

## Adicionar à solução {#add-to-the-solution}

- Um novo ficheiro ou pasta: clique com o botão direito no projeto, no painel **Projetos**, e utilize o respetivo menu **Adicionar**.
- Outro projeto: clique com o botão direito na solução e escolha **Adicionar**.
- Um pacote NuGet: escolha **Projeto > Gerir pacotes**.

Se a solução tiver vários projetos que podem ser executados, selecione no painel **Projetos** o que quer iniciar e escolha **Projeto > Definir como projeto de arranque**.
