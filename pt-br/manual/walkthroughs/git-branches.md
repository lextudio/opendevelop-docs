<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Fazer merge de branches no Git

Trabalhe em dois branches, faça o merge e resolva um conflito.

Este é o guia passo a passo **Fazer merge de branches no Git** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abrir um repositório para praticar {#open}

Abra uma solução em um repositório Git no qual você possa fazer experiências, com todas as alterações já em commits. O guia "Guardar versões com o Git" mostra como criar um.

## 2. Criar um branch {#branch}

Clique com o botão direito no commit mais recente, escolha "Criar branch" e dê ao branch o nome idea. O OpenDevelop mostra no gráfico o branch em que você está.

Botão no IDE: **Abrir o Git Workbench**

## 3. Fazer um commit no branch {#first}

Confira se você está no branch idea: se não estiver, clique duas vezes no nome dele no gráfico. Altere uma linha de um arquivo, salve-o e faça o commit no painel "Alterações do Git".

Depois marque esta etapa como concluída.

## 4. Alterar a mesma linha no branch principal {#second}

Clique duas vezes no nome do branch principal no gráfico. O arquivo volta a ter o texto antigo. Altere a mesma linha de outro jeito, salve e faça o commit.

Depois marque esta etapa como concluída.

## 5. Fazer o merge {#merge}

Clique com o botão direito em idea no gráfico e escolha "Fazer merge para o branch atual". Os dois branches alteraram a mesma linha, por isso o Git não consegue decidir, e o painel "Alterações do Git" mostra um conflito. "Abortar" levaria você de volta ao ponto em que estava.

Depois marque esta etapa como concluída.

## 6. Resolver o conflito {#resolve}

Clique duas vezes no arquivo no painel "Alterações do Git". As duas versões ficam em cima e o resultado fica embaixo. Escolha "Esquerda", "Direita" ou "Ambos", ou escreva a linha você mesmo. Depois escolha "Marcar como resolvido" e, no painel "Alterações do Git", "Continuar".

Depois marque esta etapa como concluída.

## 7. Ver o resultado {#look}

O gráfico mostra como os dois branches se juntam. Você não precisa mais do branch idea: clique com o botão direito no nome dele para excluí-lo. Seus commits permanecem.

Botão no IDE: **Abrir o Git Workbench**

## Saiba mais {#read-more}

- [Git](../../../manual/git.md)
