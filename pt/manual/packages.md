# Pacotes NuGet

Um pacote NuGet é uma biblioteca que adiciona a um projeto. O OpenDevelop adiciona, atualiza e remove pacotes na janela **Gerir pacotes** e escreve o resultado no ficheiro de projeto.

Estes passos foram experimentados em macOS com um projeto Windows Forms e a origem de pacotes nuget.org.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Usar um pacote NuGet](walkthroughs/use-a-package.md).
<!-- /walkthroughs -->

## Adicionar um pacote {#add-a-package}

1. Selecione o projeto no painel **Projetos**.
2. Escolha **Projeto > Gerir pacotes**. A janela abre-se com o separador **Disponíveis** e uma lista de pacotes populares.
3. Escreva um nome na caixa de pesquisa e prima Enter, ou escolha um pacote da lista. O painel à direita mostra os detalhes do pacote selecionado, como o autor, a versão, a licença e as dependências.
4. Prima **Adicionar** na linha do pacote.

![A janela Gerir pacotes com o separador Disponíveis](../../manual/images/manage-packages.png)

O OpenDevelop adiciona uma linha ao ficheiro de projeto, por exemplo:

```xml
<PackageReference Include="Serilog" Version="4.4.2" />
```

O pacote é restaurado da próxima vez que compilar. **Projeto > Restaurar pacotes** transfere os pacotes a que um projeto faz referência sem compilar. Até lá, o separador **Instalados** diz "Not restored yet" para o pacote.

**Restaurar pacotes** utiliza o SDK que escolheu em **Ferramentas > Opções > Geral > SDK .NET**. Não é executado em [modo restrito](workspace-trust.md). Experimentei ambos em macOS.

## Remover ou atualizar um pacote {#remove-or-update-a-package}

O separador **Instalados** apresenta os pacotes do projeto. Prima **Remover** numa linha para retirar um pacote; a respetiva linha é removida do ficheiro de projeto. O separador **Atualizações** apresenta os pacotes com uma versão mais recente. Estava vazio no teste, pelo que a atualização não foi experimentada.

A janela tem mais separadores: **Recentes**, **Dependências**, **Consolidar** e **Pacotes centrais**. Não foram experimentados.

## Pacotes de toda a solução {#solution-packages}

A partir da versão 6.0.1, **Gerir pacotes** também funciona em todos os projetos em conjunto. Selecione a solução no painel **Projetos**, clique nela com o botão direito e escolha **Gerir pacotes...**. Funciona nos projetos no estilo SDK. Uma solução com um único projeto conta como esse projeto.

- **Instalados** tem uma linha para cada pacote, com a versão mais alta que um projeto utiliza. Os detalhes apresentam os projetos e as respetivas versões.
- **Atualizações** apresenta um pacote assim que um projeto fica desatualizado. **Atualizar tudo** atualiza todos os projetos desatualizados.
- **Gerir** numa linha apresenta os projetos, cada um com uma caixa de verificação. Em **Instalados** e **Disponíveis**, um visto significa que o projeto tem o pacote: marque-o para instalar o pacote, desmarque-o para o remover. Um projeto que tem o pacote mantém a sua versão. Para mudar a versão, utilize **Atualizações** ou **Consolidar**. Em **Atualizações**, só pode marcar projetos que tenham uma versão mais antiga.

Se a sua solução mantém as versões em `Directory.Packages.props`, uma atualização altera a versão partilhada. Passa então a contar também para projetos que não marcou, e estes são restaurados na compilação seguinte. Um projeto com `VersionOverride` altera apenas a sua própria versão. Estas versões também aparecem no gestor de pacotes, no painel **Projetos** e no painel **Propriedades**.

Um projeto com várias entradas `PackageReference` para o mesmo pacote, por exemplo uma para cada estrutura de destino, não é atualizado. A mensagem indica que edite o ficheiro de projeto. `packages.config` não é suportado aqui.

## Enquanto uma operação está em curso {#package-operations}

A partir da versão 6.0.1, a linha na parte inferior da janela indica o que está a acontecer, com uma barra de progresso por cima. Indica cada alteração e o respetivo número, como **A atualizar Serilog para 4.4.2 em Lib (2 de 4)**. Primeiro são alterados todos os projetos e depois são restaurados em conjunto. Durante a restauração, a linha mostra o tempo e a última linha da saída.

Prima **Cancelar** ao lado da linha, ou Escape, para parar. O que já estiver restaurado nessa altura permanece, e o resto é reposto. Fechar a janela não cancela.

Se não for possível restaurar um projeto, o respetivo ficheiro volta ao que era antes, como no Visual Studio. Os outros projetos continuam alterados. Em `Directory.Packages.props`, as versões utilizadas pelo projeto que falhou são repostas, para todos os projetos. O OpenDevelop não substitui um ficheiro que tenha outras alterações, e a mensagem indica-o.

## Origens de pacotes {#package-sources}

A lista pendente por cima da caixa de pesquisa escolhe onde a pesquisa procura. A lista é a de **Ferramentas > Opções > Gestão de pacotes > Origens de pacotes**. Assinale **Incluir versões preliminares** para ver versões de pré-visualização; isto não foi experimentado.

## A verificação das assinaturas {#signatures}

O NuGet verifica a assinatura de um pacote antes de o instalar. Quando essa verificação falha no seu computador apesar de o pacote ser bom, pode desativá-la, em macOS e Linux: assinale **Não verificar as assinaturas dos pacotes NuGet** em **Ferramentas > Opções > Gestão de pacotes > Geral**. Sem a verificação, ninguém repara num pacote falsificado ou alterado, por isso deixe-a ativada, a menos que precise disto. Em Windows, o NuGet verifica sempre. Não experimentei esta opção.

## A Consola de Gestão de Pacotes {#the-package-manager-console}

**Ver > Consola de gestão de pacotes** abre um separador do painel **Terminal** chamado "Package Manager Console" com o nome do projeto. Abriu-se e mostrou uma linha de comandos vazia. O que aceita não foi experimentado.
