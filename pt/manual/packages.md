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
<PackageReference Include="Newtonsoft.Json" Version="13.0.4" />
```

O pacote é restaurado da próxima vez que compilar. **Projeto > Restaurar pacotes** transfere os pacotes a que um projeto faz referência sem compilar. Até lá, o separador **Instalados** diz "Not restored yet" para o pacote.

**Restaurar pacotes** utiliza o SDK que escolheu em **Ferramentas > Opções > Geral > SDK .NET**. Não é executado em [modo restrito](workspace-trust.md). Experimentei ambos em macOS.

## Remover ou atualizar um pacote {#remove-or-update-a-package}

O separador **Instalados** apresenta os pacotes do projeto. Prima **Remover** numa linha para retirar um pacote; a respetiva linha é removida do ficheiro de projeto. O separador **Atualizações** apresenta os pacotes com uma versão mais recente. Estava vazio no teste, pelo que a atualização não foi experimentada.

A janela tem mais separadores: **Recentes**, **Dependências**, **Consolidar** e **Pacotes centrais**. Não foram experimentados.

## Origens de pacotes {#package-sources}

A lista pendente por cima da caixa de pesquisa escolhe onde a pesquisa procura. A lista é a de **Ferramentas > Opções > Gestão de pacotes > Origens de pacotes**. Assinale **Incluir versões preliminares** para ver versões de pré-visualização; isto não foi experimentado.

## A verificação das assinaturas {#signatures}

O NuGet verifica a assinatura de um pacote antes de o instalar. Quando essa verificação falha no seu computador apesar de o pacote ser bom, pode desativá-la, em macOS e Linux: assinale **Não verificar as assinaturas dos pacotes NuGet** em **Ferramentas > Opções > Gestão de pacotes > Geral**. Sem a verificação, ninguém repara num pacote falsificado ou alterado, por isso deixe-a ativada, a menos que precise disto. Em Windows, o NuGet verifica sempre. Não experimentei esta opção.

## A Consola de Gestão de Pacotes {#the-package-manager-console}

**Ver > Consola de gestão de pacotes** abre um separador do painel **Terminal** chamado "Package Manager Console" com o nome do projeto. Abriu-se e mostrou uma linha de comandos vazia. O que aceita não foi experimentado.
