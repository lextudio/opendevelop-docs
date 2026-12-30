<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Guardar versões com o Git

Veja o que alterou, faça o commit e volte a encontrá-lo no histórico.

Este é o guia passo a passo **Guardar versões com o Git** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu.

## 1. Abrir um repositório {#open}

Abra uma solução cuja pasta seja um repositório Git. Para uma solução nova, execute antes estes comandos no painel "Terminal":

```bash
git init
dotnet new gitignore
```

## 2. Alterar um ficheiro {#change}

Altere algumas linhas no editor e guarde o ficheiro. A margem mostra que linhas são novas ou foram alteradas.

## 3. Ver as suas alterações {#changes}

O painel "Alterações Git" lista os ficheiros alterados. Faça duplo clique num deles para o comparar com o último commit.

Botão no IDE: **Mostrar alterações Git**

## 4. Fazer um commit {#commit}

No painel "Alterações Git", prepare com o botão mais os ficheiros que pertencem ao mesmo assunto. Escreva em poucas palavras o que fez e escolha "Commit". Depois marque este passo como concluído.

## 5. Ver o histórico {#history}

O Git Workbench mostra todos os commits e ramos. Selecione um commit para ver o que alterou.

Botão no IDE: **Abrir o Git Workbench**

## 6. Trabalhar num ramo {#branch}

Num ramo pode experimentar sem mexer na versão principal. No Git Workbench, clique com o botão direito no commit mais recente e crie um ramo. Para voltar a outro ramo, faça duplo clique no nome dele. Depois marque este passo como concluído.

## Saber mais {#read-more}

- [Git](../../../manual/git.md)
