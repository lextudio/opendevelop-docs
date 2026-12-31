# Pacotes NuGet

Um pacote NuGet é uma biblioteca que você adiciona a um projeto. O OpenDevelop adiciona, atualiza e remove pacotes na janela **Gerenciar Pacotes** e grava o resultado no arquivo de projeto.

Esses passos foram testados no macOS com um projeto Windows Forms e a origem de pacotes nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Use um pacote NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Adicionar um pacote {#add-a-package}

1. Selecione o projeto no painel **Projetos**.
2. Escolha **Projeto > Gerenciar Pacotes...**. A janela abre com a guia **Disponíveis** e uma lista de pacotes populares.
3. Digite um nome na caixa de pesquisa e pressione Enter, ou escolha um pacote na lista. O painel à direita mostra os detalhes do pacote selecionado, como o autor, a versão, a licença e as dependências.
4. Pressione **Adicionar** na linha do pacote.

![A janela Gerenciar Pacotes com a guia Disponíveis](../../manual/images/manage-packages.png)

O OpenDevelop adiciona uma linha ao arquivo de projeto, por exemplo:

```xml
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

O pacote é restaurado na próxima vez que você compilar. **Projeto > Restaurar Pacotes** baixa os pacotes que um projeto referencia sem compilar. Até lá, a guia **Instalados** diz "Not restored yet" para o pacote.

**Restaurar Pacotes** usa o SDK que você escolheu em **Ferramentas > Opções > Geral > .NET SDK**. Ele não é executado no [Modo Restrito](workspace-trust.md). Testei os dois no macOS.

## Remover ou atualizar um pacote {#remove-or-update-a-package}

A guia **Instalados** lista os pacotes do projeto. Pressione **Remover** em uma linha para tirar um pacote; a linha dele é removida do arquivo de projeto. A guia **Atualizações** lista os pacotes que têm uma versão mais nova. Ela estava vazia no teste, portanto a atualização não foi testada.

A janela tem mais guias: **Recentes**, **Dependências**, **Consolidar** e **Pacotes centrais**. Elas não foram testadas.

## Origens de pacotes {#package-sources}

A lista suspensa acima da caixa de pesquisa escolhe onde a busca procura. A lista é a de **Ferramentas > Opções > Gerenciamento de Pacotes > Origens de Pacotes**. Marque **Incluir Pré-lançamentos** para ver versões prévias; isso não foi testado.

## A verificação de assinaturas {#signatures}

O NuGet verifica a assinatura de um pacote antes de instalá-lo. Quando essa verificação falha no seu computador embora o pacote seja bom, você pode desativá-la no macOS e no Linux: marque **Não verificar as assinaturas dos pacotes NuGet** em **Ferramentas > Opções > Gerenciamento de Pacotes > Geral**. Sem a verificação, ninguém percebe um pacote falsificado ou alterado, portanto deixe-a ativada, a menos que precise disso. No Windows, o NuGet sempre verifica. Não testei essa opção.

## O Console do Gerenciador de Pacotes {#the-package-manager-console}

**Exibir > Console do Gerenciador de Pacotes** abre uma guia do painel **Terminal** chamada "Package Manager Console" com o nome do projeto. Ela abriu e mostrou um prompt vazio. O que ela aceita não foi testado.
