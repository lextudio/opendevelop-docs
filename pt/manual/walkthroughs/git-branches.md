<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Fazer o merge de ramos no Git

Trabalhe em dois ramos, faça o merge e resolva um conflito.

Este é o guia passo a passo **Fazer o merge de ramos no Git** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir um repositório para praticar {#open}

Abra uma solução num repositório Git em que possa fazer experiências e com todas as alterações já em commits. O guia "Guardar versões com o Git" mostra como criar um.

## 2. Criar um ramo {#branch}

Clique com o botão direito no commit mais recente, escolha "Criar ramo" e dê ao ramo o nome idea. O OpenDevelop mostra no gráfico o ramo em que está.

Botão no IDE: **Abrir o Git Workbench**

## 3. Fazer um commit no ramo {#first}

Confirme que está no ramo idea: se não estiver, faça duplo clique no nome dele no gráfico. Altere uma linha de um ficheiro, guarde-o e faça o commit no painel "Alterações Git".

Depois marque este passo como concluído.

## 4. Alterar a mesma linha no ramo principal {#second}

Faça duplo clique no nome do ramo principal no gráfico. O ficheiro volta a ter o texto antigo. Altere a mesma linha de outra maneira, guarde e faça o commit.

Depois marque este passo como concluído.

## 5. Fazer o merge {#merge}

Clique com o botão direito em idea no gráfico e escolha "Fazer merge para o ramo atual". Os dois ramos alteraram a mesma linha, por isso o Git não consegue decidir e o painel "Alterações Git" mostra um conflito. "Abortar" voltaria ao ponto em que estava.

Depois marque este passo como concluído.

## 6. Resolver o conflito {#resolve}

Faça duplo clique no ficheiro no painel "Alterações Git". As duas versões estão em cima e o resultado está em baixo. Escolha "Esquerda", "Direita" ou "Ambos", ou escreva a linha à mão. Depois escolha "Marcar como resolvido" e, no painel "Alterações Git", "Continuar".

Depois marque este passo como concluído.

## 7. Ver o resultado {#look}

O gráfico mostra como os dois ramos se juntam. Já não precisa do ramo idea: clique com o botão direito no nome dele para o eliminar. Os seus commits mantêm-se.

Botão no IDE: **Abrir o Git Workbench**

## Saber mais {#read-more}

- [Git](../../../manual/git.md)
