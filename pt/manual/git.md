# Git

O OpenDevelop mostra o estado Git dos seus ficheiros. Também tem duas vistas para um repositório:

- **[Alterações Git](#stage-and-commit)** prepara e faz commit das suas alterações.
- **[Git Workbench](#git-workbench)** mostra o grafo de todos os commits e trabalha com ramos, etiquetas e entradas de stash.

Utilizam o `git` do seu computador, com as suas definições, o seu início de sessão e os seus hooks. Se o OpenDevelop não o encontrar, [defina o respetivo caminho](#options).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Guardar versões com o Git](walkthroughs/use-git.md), [Fazer o merge de ramos no Git](walkthroughs/git-branches.md), [Trabalhar com o GitHub](walkthroughs/use-github.md).
<!-- /walkthroughs -->

## O que o painel Projetos mostra {#what-the-projects-pad-shows}

Quando a pasta de uma solução é um repositório Git, um ficheiro que alterou tem uma pequena marca no ícone no painel **Projetos**.

![Um ficheiro alterado assinalado no painel Projetos](../../manual/images/git.png)

## Linhas alteradas no editor {#changed-lines-in-the-editor}

Num ficheiro que o Git acompanha, uma barra na margem à esquerda do código assinala as linhas que diferem do último commit:

| Cor | Significado |
|---|---|
| Verde | Linhas que adicionou |
| Azul | Linhas que alterou e a linha acima das linhas que removeu |
| Amarelo | Linhas que alterou desde a última vez que guardou o ficheiro |

Uma linha adicionada junto a uma linha alterada é assinalada a azul, como parte da alteração. As barras também aparecem num ficheiro que não esteja na solução aberta.

Apontar para uma barra destina-se a mostrar a versão com commit dessas linhas num popup; isto não foi experimentado.

## Comandos {#commands}

Clique com o botão direito numa solução, projeto, pasta ou ficheiro no painel **Projetos**. Estes comandos estão no fim do menu:

| Para fazer isto | Comando | O que se abre |
|---|---|---|
| Fazer commit das suas alterações | **Commit Git** | **Alterações Git** |
| Ver o que mudou | **Diff Git** | A [comparação](#compare-a-file) de um ficheiro, ou **Alterações Git** para uma pasta |
| Ler o histórico | **Mostrar registo Git** | O registo no painel **Saída** |
| Ver o grafo do repositório | **Mostrar no Git Workbench** | **Git Workbench** |

## Preparar e fazer commit {#stage-and-commit}

Abra **Ver > Alterações Git**. O painel está à direita.

A partir da 6.0.1, se a solução ou a pasta aberta não estiver num repositório Git, escolha **Criar repositório Git** no painel. Este cria o repositório nessa pasta, adiciona um `.gitignore` para .NET se não existir nenhum e não faz nenhum commit. O primeiro ramo recebe o nome indicado pela sua definição do Git `init.defaultBranch`. A área de trabalho tem de ser [fidedigna](first-project.md#open-a-project-you-already-have).

1. Aponte para um ficheiro em **Not staged** e escolha **Preparar**, ou **Preparar tudo** acima da lista.
2. Escreva a mensagem de commit.
3. Escolha **Commit**, ou prima Ctrl+Enter na mensagem.

Para corrigir o último commit, selecione primeiro **Emendar**. Se a mensagem estiver vazia, o OpenDevelop preenche a do último commit.

**Descartar alterações** elimina o que não está preparado. O OpenDevelop pergunta duas vezes. Os ficheiros novos são eliminados. Não pode anular isto.

Os botões no topo fazem fetch, pull, push e stash. Um número em **Pull** ou **Push** indica quantos commits aguardam.

A partir da 6.0.1, depois de um commit o painel mostra o respetivo hash e assunto. Num repositório sem remoto, **Fetch**, **Pull** e **Push** ficam esbatidos.

Um ficheiro aparece na lista assim que o guarda, cria, elimina ou muda o nome no OpenDevelop.

## Comparar um ficheiro {#compare-a-file}

Faça duplo clique num ficheiro em **Alterações Git** ou nos detalhes de um commit. Um separador mostra o ficheiro inteiro antes e depois, lado a lado. Alt+Down e Alt+Up vão para a alteração seguinte e anterior.

![Alterações Git à direita e a comparação de Program.cs](../../manual/images/git-changes.png)

Para alterações sem commit, não precisa de aceitar o ficheiro inteiro:

- **Uma alteração:** utilize os botões entre os dois lados para a preparar, anular a preparação ou descartar.
- **Algumas linhas:** selecione-as, clique com o botão direito e escolha **Preparar linhas selecionadas**, **Anular preparação das linhas selecionadas** ou **Descartar linhas selecionadas**.

Um ficheiro que não seja texto UTF-8 só pode ser preparado por inteiro.

## Git Workbench {#git-workbench}

Abra **Ver > Git Workbench**. Um separador mostra os 300 commits mais recentes com os respetivos ramos, etiquetas e entradas de stash. **Carregar mais** obtém os mais antigos.

![O grafo de um pequeno repositório no Git Workbench](../../manual/images/git-workbench.png)

| Para fazer isto | Como |
|---|---|
| Ver um commit e os respetivos ficheiros | Selecione-o |
| Comparar dois commits | Selecione ambos |
| Encontrar um commit | Escreva uma mensagem, autor, ramo, etiqueta ou hash em **Procurar commits** e prima Enter. Só pesquisa nos commits carregados |
| Mostrar um ramo, ou ocultar os remotos | Utilize a lista de ramos e **Mostrar ramos remotos** na barra de ferramentas |
| Criar um ramo ou uma etiqueta, fazer cherry-pick, reverter, fazer checkout ou repor | Clique com o botão direito num commit |
| Fazer checkout, merge, rebase, push, mudar o nome ou eliminar um ramo | Clique com o botão direito no nome no grafo. Um duplo clique faz checkout |
| Aplicar ou descartar uma entrada de stash | Clique nela com o botão direito |

Antes de um comando perder trabalho, reescrever commits ou alterar um remoto, o OpenDevelop pergunta.

Se um ficheiro aberto tiver texto que não guardou, um checkout e um hard reset perguntam primeiro. **Cancelar** mantém o texto.

Se o repositório tiver submódulos, escolha um deles na lista de repositórios.

### Ver que etiquetas foram enviadas {#see-which-tags-are-pushed}

| O grafo mostra | A etiqueta |
|---|---|
| `v1.0 \| origin` | Está no remoto `origin` |
| `v1.0 \| ↑` | Não está em nenhum remoto |
| `v1.0 \| origin ≠` | Está noutro commit em `origin` |
| `v1.0` | Desconhecido. Escolha **Atualizar** para consultar o remoto |

Quando faz push de um ramo, o OpenDevelop oferece as etiquetas que o remoto não tem, mas não as seleciona: uma etiqueta pode iniciar um lançamento. Para fazer push ou eliminar uma única etiqueta, clique nela com o botão direito.

## Resolver conflitos {#resolve-conflicts}

Quando um merge, rebase, cherry-pick ou revert para num conflito, **Alterações Git** abre-se e mostra **Continuar** e **Abortar**.

1. Faça duplo clique num ficheiro com um conflito. Os dois lados estão no topo e o resultado em baixo.
2. Para cada conflito, escolha **Esquerda**, **Direita** ou **Ambos** à esquerda do resultado, ou edite o resultado. Alt+Down vai para o conflito seguinte, Alt+Up para o anterior.
3. Quando **Conflitos por resolver** for 0, escolha **Marcar como resolvido**. Isto guarda o ficheiro, prepara-o e fecha o separador.
4. Quando todos os ficheiros estiverem resolvidos, escolha **Continuar** em **Alterações Git**. Após um merge, isto cria o commit de merge.

![Três conflitos em Plant.cs, com Esquerda, Direita e Ambos junto a cada um](../../manual/images/git-merge.png)

Para ficar com um dos lados de um ficheiro inteiro, clique nele com o botão direito em **Alterações Git** e escolha **Usar um dos lados**. É também assim para imagens e para um ficheiro que um dos lados eliminou.

**Abortar** regressa ao estado anterior. Os conflitos que resolveu perdem-se.

## Opções {#options}

Em **Ferramentas > Opções > Suplemento Git**:

| Opção | Predefinição |
|---|---|
| **Adicionar automaticamente os ficheiros novos ao Git** | Ativada |
| **Remover automaticamente do Git os ficheiros eliminados** | Ativada |
| **Caminho do git (vazio: procurar)** | Vazio |
| **Git Workbench: commits a carregar de cada vez** | 300 |
| **Git Workbench: consultar as tags dos remotos ao abrir um repositório, para mostrar quais já foram enviadas** | Ativada |

## Limites {#limits}

- Numa pasta em que não [confia](workspace-trust.md), pode ver o repositório, mas não alterá-lo: o `git` pode arrancar programas que o repositório indique.
- Não há rebase interativo, e não pode adicionar nem editar remotos.
- A [versão Web](web.md) também tem estas vistas, para repositórios do GitHub. Não tem [hooks, SSH nem Git LFS](web.md#git).

Os programadores experimentaram estas vistas em Windows e macOS, e o separador que [resolve conflitos](#resolve-conflicts) só em Windows. Não os experimentei.

## Outro trabalho com Git {#other-git-work}

Para tudo o resto, abra o painel **Terminal** e utilize aí o `git`. O **Git Workbench** mostra o resultado por si. O terminal começa na pasta do projeto em que clica com o botão direito em **Abrir no Terminal**.

Para clonar um repositório do GitHub, consulte [GitHub](github.md).
