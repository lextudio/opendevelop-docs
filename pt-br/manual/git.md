# Git

O OpenDevelop mostra o status do Git dos seus arquivos. Ele também tem duas exibições para um repositório:

- **[Alterações do Git](#stage-and-commit)** adiciona as suas alterações ao stage e faz o commit delas.
- **[Git Workbench](#git-workbench)** mostra o gráfico de todos os commits e trabalha com branches, tags e entradas de stash.

Elas usam o `git` do seu computador, com as suas configurações, o seu login e os seus hooks. Se o OpenDevelop não o encontrar, [defina o caminho dele](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Guardar versões com o Git](walkthroughs/use-git.md), [Fazer merge de branches no Git](walkthroughs/git-branches.md), [Trabalhar com o GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## O que o painel Projetos mostra {#what-the-projects-pad-shows}

Quando a pasta de uma solução é um repositório Git, um arquivo que você alterou tem uma pequena marca no ícone no painel **Projetos**.

![Um arquivo alterado marcado no painel Projetos](../../manual/images/git.png)

## Linhas alteradas no editor {#changed-lines-in-the-editor}

Em um arquivo que o Git rastreia, uma barra na margem à esquerda do código marca as linhas que diferem do último commit:

| Cor | Significado |
|---|---|
| Verde | Linhas que você adicionou |
| Azul | Linhas que você alterou, e a linha acima de linhas que você removeu |
| Amarelo | Linhas que você alterou desde a última vez que salvou o arquivo |

Uma linha adicionada ao lado de uma linha alterada é marcada em azul, como parte da alteração. As barras também aparecem para um arquivo que não está na solução aberta.

Apontar para uma barra deveria mostrar a versão do commit dessas linhas em um pop-up; isso não foi testado.

## Comandos {#commands}

Clique com o botão direito em uma solução, projeto, pasta ou arquivo no painel **Projetos**. Estes comandos estão no fim do menu:

| Para fazer isto | Comando | O que abre |
|---|---|---|
| Fazer commit das suas alterações | **Git Commit** | **Alterações do Git** |
| Ver o que mudou | **Git Diff** | A [comparação](#compare-a-file) de um arquivo, ou **Alterações do Git** para uma pasta |
| Ler o histórico | **Git Show Log** | O log no painel **Saída** |
| Ver o gráfico do repositório | **Mostrar no Git Workbench** | **Git Workbench** |

## Stage e commit {#stage-and-commit}

Abra **Exibir > Alterações do Git**. O painel fica à direita.

A partir da 6.0.1, se a solução ou a pasta aberta não estiver em um repositório Git, escolha **Criar repositório Git** no painel. Ele cria o repositório nessa pasta, adiciona um `.gitignore` para .NET se não houver um e não faz nenhum commit. O primeiro branch recebe o nome indicado pela sua configuração do Git `init.defaultBranch`. O workspace precisa ser [confiável](first-project.md#open-a-project-you-already-have).

1. Aponte para um arquivo em **Not staged** e escolha **Adicionar ao stage**, ou **Adicionar tudo ao stage** acima da lista.
2. Escreva a mensagem de commit.
3. Escolha **Commit**, ou pressione Ctrl+Enter na mensagem.

Para corrigir o último commit, selecione **Emendar** primeiro. Se a mensagem estiver vazia, o OpenDevelop preenche com a do último commit.

**Descartar alterações** joga fora o que não está no stage. O OpenDevelop pergunta duas vezes. Os arquivos novos são excluídos. Não é possível desfazer isso.

Os botões no topo fazem fetch, pull, push e stash. Um número em **Pull** ou **Push** diz quantos commits estão esperando.

A partir da 6.0.1, depois de um commit o painel mostra o hash e o assunto dele. Em um repositório sem remoto, **Fetch**, **Pull** e **Push** ficam acinzentados.

Um arquivo aparece na lista assim que você o salva, cria, exclui ou renomeia no OpenDevelop.

## Comparar um arquivo {#compare-a-file}

Clique duas vezes em um arquivo em **Alterações do Git** ou nos detalhes de um commit. Uma guia mostra o arquivo inteiro antes e depois, lado a lado. Alt+Down e Alt+Up vão para a próxima alteração e para a anterior.

![Alterações do Git à direita e a comparação de Program.cs](../../manual/images/git-changes.png)

Para alterações que não estão em um commit, você não precisa levar o arquivo inteiro:

- **Uma alteração:** use os botões entre os dois lados para adicionar ao stage, remover do stage ou descartá-la.
- **Algumas linhas:** selecione-as, clique com o botão direito e escolha **Adicionar linhas selecionadas ao stage**, **Remover linhas selecionadas do stage** ou **Descartar linhas selecionadas**.

Um arquivo que não é texto UTF-8 só pode ser adicionado ao stage inteiro.

## Git Workbench {#git-workbench}

Abra **Exibir > Git Workbench**. Uma guia mostra os 300 commits mais recentes, com os branches, as tags e as entradas de stash deles. **Carregar mais** obtém os mais antigos.

![O gráfico de um pequeno repositório no Git Workbench](../../manual/images/git-workbench.png)

| Para fazer isto | Como |
|---|---|
| Ver um commit e os arquivos dele | Selecione-o |
| Comparar dois commits | Selecione os dois |
| Localizar um commit | Digite uma mensagem, autor, branch, tag ou hash em **Localizar commits** e pressione Enter. A busca examina apenas os commits carregados |
| Mostrar um branch, ou ocultar os remotos | Use a lista de branches e **Mostrar branches remotos** na barra de ferramentas |
| Criar um branch ou uma tag, fazer cherry-pick, revert, checkout ou reset | Clique com o botão direito em um commit |
| Fazer checkout, merge, rebase, push, renomear ou excluir um branch | Clique com o botão direito no nome dele no gráfico. Um clique duplo faz o checkout |
| Aplicar ou descartar uma entrada de stash | Clique nela com o botão direito |

Antes que um comando perca trabalho, reescreva commits ou altere um remoto, o OpenDevelop pergunta.

Se um arquivo aberto tiver texto que você não salvou, um checkout e um reset hard perguntam antes. **Cancelar** mantém o texto.

Se o repositório tiver submódulos, escolha um deles na lista de repositórios.

### Ver quais tags foram enviadas {#see-which-tags-are-pushed}

| O gráfico mostra | A tag |
|---|---|
| `v1.0 \| origin` | Está no remoto `origin` |
| `v1.0 \| ↑` | Não está em nenhum remoto |
| `v1.0 \| origin ≠` | Está em outro commit em `origin` |
| `v1.0` | Desconhecido. Escolha **Atualizar** para consultar o remoto |

Quando você faz push de um branch, o OpenDevelop oferece as tags que o remoto não tem, mas não as seleciona: uma tag pode iniciar um lançamento. Para fazer push ou excluir uma única tag, clique nela com o botão direito.

## Resolver conflitos {#resolve-conflicts}

Quando um merge, rebase, cherry-pick ou revert para em um conflito, **Alterações do Git** se abre e mostra **Continuar** e **Abortar**.

1. Clique duas vezes em um arquivo com conflito. Os dois lados ficam no topo, e o resultado, abaixo.
2. Para cada conflito, escolha **Esquerda**, **Direita** ou **Ambos** à esquerda do resultado, ou edite o resultado. Alt+Down vai para o próximo conflito, Alt+Up para o anterior.
3. Quando **Conflitos restantes** for 0, escolha **Marcar como resolvido**. Isso salva o arquivo, o adiciona ao stage e fecha a guia.
4. Quando todos os arquivos estiverem resolvidos, escolha **Continuar** em **Alterações do Git**. Depois de um merge, isso cria o commit de merge.

![Três conflitos em Plant.cs, com Esquerda, Direita e Ambos ao lado de cada um](../../manual/images/git-merge.png)

Para ficar com um lado de um arquivo inteiro, clique nele com o botão direito em **Alterações do Git** e escolha **Usar um dos lados**. Essa é também a forma para imagens e para um arquivo que um dos lados excluiu.

**Abortar** volta ao estado anterior. Os conflitos que você resolveu são perdidos.

## Opções {#options}

Em **Ferramentas > Opções > Git AddIn**:

| Opção | Padrão |
|---|---|
| **Adicionar automaticamente os arquivos novos ao Git** | Ativada |
| **Remover automaticamente do Git os arquivos excluídos** | Ativada |
| **Caminho do git (vazio: localizar)** | Vazio |
| **Git Workbench: commits a carregar por vez** | 300 |
| **Git Workbench: ask the remotes for their tags when a repository is opened, to show which are pushed** | Ativada |

## Limites {#limits}

- Em uma pasta em que você não [confia](workspace-trust.md), você pode examinar o repositório, mas não alterá-lo: o `git` pode iniciar programas que o repositório cita.
- Não há rebase interativo, e você não pode adicionar nem editar remotos.
- A [versão Web](web.md) também tem essas exibições, para repositórios do GitHub. Ela [não tem hooks, SSH nem Git LFS](web.md#git).

Os desenvolvedores testaram essas exibições no Windows e no macOS, e a guia que [resolve conflitos](#resolve-conflicts) apenas no Windows. Eu não as testei.

## Outros trabalhos com o Git {#other-git-work}

Para todo o resto, abra o painel **Terminal** e use o `git` ali. O **Git Workbench** mostra o resultado sozinho. O terminal começa na pasta do projeto em que você clica com o botão direito e escolhe **Abrir no Terminal**.

Para clonar um repositório do GitHub, consulte [GitHub](github.md).
