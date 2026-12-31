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
<PackageReference Include="Serilog" Version="4.4.2" />
```

O pacote é restaurado na próxima vez que você compilar. **Projeto > Restaurar Pacotes** baixa os pacotes que um projeto referencia sem compilar. Até lá, a guia **Instalados** diz "Not restored yet" para o pacote.

**Restaurar Pacotes** usa o SDK que você escolheu em **Ferramentas > Opções > Geral > .NET SDK**. Ele não é executado no [Modo Restrito](workspace-trust.md). Testei os dois no macOS.

## Remover ou atualizar um pacote {#remove-or-update-a-package}

A guia **Instalados** lista os pacotes do projeto. Pressione **Remover** em uma linha para tirar um pacote; a linha dele é removida do arquivo de projeto. A guia **Atualizações** lista os pacotes que têm uma versão mais nova. Ela estava vazia no teste, portanto a atualização não foi testada.

A janela tem mais guias: **Recentes**, **Dependências**, **Consolidar** e **Pacotes centrais**. Elas não foram testadas.

## Pacotes da solução inteira {#solution-packages}

A partir da versão 6.0.1, **Gerenciar Pacotes** também funciona em todos os projetos de uma só vez. Selecione a solução no painel **Projetos**, clique nela com o botão direito e escolha **Gerenciar Pacotes...**. Ele funciona nos projetos no estilo SDK. Uma solução com um único projeto conta como esse projeto.

- **Instalados** tem uma linha para cada pacote, com a versão mais alta que um projeto usa. Os detalhes listam os projetos e as versões deles.
- **Atualizações** lista um pacote assim que um projeto fica desatualizado. **Atualizar Tudo** atualiza todos os projetos desatualizados.
- **Gerenciar** em uma linha lista os projetos, cada um com uma caixa de seleção. Em **Instalados** e **Disponíveis**, a marca significa que o projeto tem o pacote: marque-a para instalar o pacote, desmarque-a para removê-lo. Um projeto que tem o pacote mantém a sua versão. Para mudar a versão, use **Atualizações** ou **Consolidar**. Em **Atualizações**, só é possível marcar projetos que têm uma versão mais antiga.

Se a sua solução mantém as versões em `Directory.Packages.props`, uma atualização altera a versão compartilhada. Ela então também vale para projetos que você não marcou, e eles são restaurados na próxima compilação. Um projeto com `VersionOverride` altera apenas a própria versão. Essas versões também aparecem no gerenciador de pacotes, no painel **Projetos** e no painel **Propriedades**.

Um projeto com várias entradas `PackageReference` para um mesmo pacote, por exemplo uma para cada estrutura de destino, não é atualizado. A mensagem pede para editar o arquivo de projeto. `packages.config` não tem suporte aqui.

## Enquanto uma operação está em andamento {#package-operations}

A partir da versão 6.0.1, a linha na parte inferior da janela informa o que está acontecendo, com uma barra de progresso acima. Ela indica cada alteração e o seu número, como **Atualizando Serilog para 4.4.2 em Lib (2 de 4)**. Todos os projetos são alterados primeiro e depois restaurados juntos. Durante a restauração, a linha mostra o tempo e a última linha da saída.

Pressione **Cancelar** ao lado da linha, ou Escape, para parar. O que já foi restaurado até esse momento permanece, e o restante é desfeito. Fechar a janela não cancela.

Se um projeto não puder ser restaurado, o arquivo dele volta ao que era antes, como no Visual Studio. Os outros projetos continuam alterados. Em `Directory.Packages.props`, as versões que o projeto com falha usa voltam ao valor anterior, para todos os projetos. O OpenDevelop não sobrescreve um arquivo que tenha outras alterações, e a mensagem informa isso.

## Origens de pacotes {#package-sources}

A lista suspensa acima da caixa de pesquisa escolhe onde a busca procura. A lista é a de **Ferramentas > Opções > Gerenciamento de Pacotes > Origens de Pacotes**. Marque **Incluir Pré-lançamentos** para ver versões prévias; isso não foi testado.

## A verificação de assinaturas {#signatures}

O NuGet verifica a assinatura de um pacote antes de instalá-lo. Quando essa verificação falha no seu computador embora o pacote seja bom, você pode desativá-la no macOS e no Linux: marque **Não verificar as assinaturas dos pacotes NuGet** em **Ferramentas > Opções > Gerenciamento de Pacotes > Geral**. Sem a verificação, ninguém percebe um pacote falsificado ou alterado, portanto deixe-a ativada, a menos que precise disso. No Windows, o NuGet sempre verifica. Não testei essa opção.

## O Console do Gerenciador de Pacotes {#the-package-manager-console}

**Exibir > Console do Gerenciador de Pacotes** abre uma guia do painel **Terminal** chamada "Package Manager Console" com o nome do projeto. Ela abriu e mostrou um prompt vazio. O que ela aceita não foi testado.
