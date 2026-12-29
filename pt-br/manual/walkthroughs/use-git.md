<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Guardar versões com o Git

Veja o que você alterou, faça o commit e encontre-o de novo no histórico.

Este é o guia passo a passo **Guardar versões com o Git** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez.

## 1. Abrir um repositório {#open}

Abra uma solução cuja pasta seja um repositório Git. Para uma solução nova, execute antes estes comandos no painel "Terminal":

```bash
git init
dotnet new gitignore
```

## 2. Alterar um arquivo {#change}

Altere algumas linhas no editor e salve o arquivo. A margem mostra quais linhas são novas ou foram alteradas.

## 3. Ver suas alterações {#changes}

O painel "Alterações do Git" lista os arquivos alterados. Clique duas vezes em um deles para compará-lo com o último commit.

Botão no IDE: **Mostrar alterações do Git**

## 4. Fazer um commit {#commit}

No painel "Alterações do Git", prepare com o botão de mais os arquivos que pertencem juntos. Escreva em poucas palavras o que você fez e escolha "Commit". Depois marque esta etapa como concluída.

## 5. Ver o histórico {#history}

O Git Workbench mostra todos os commits e branches. Selecione um commit para ver o que ele alterou.

Botão no IDE: **Abrir o Git Workbench**

## 6. Trabalhar em um branch {#branch}

Em um branch você pode experimentar sem mexer na versão principal. No Git Workbench, clique com o botão direito no commit mais recente e crie um branch. Para voltar a outro branch, clique duas vezes no nome dele. Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [Git](../../../manual/git.md)
