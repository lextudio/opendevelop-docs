<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Escrever um programa em TypeScript

Crie, execute e depure um programa para o Node.js. O Node.js precisa estar instalado.

Este é o guia passo a passo **Escrever um programa em TypeScript** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar um programa {#create}

Escolha "Arquivo > Novo > Solução". Na janela, escolha "Node Project", defina a linguagem como TypeScript, digite um nome e crie a solução.

## 2. Escreva o programa {#write}

Abra index.ts na pasta src e substitua o texto por estas linhas:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

O preenchimento de nomes e as marcas de erro vêm do servidor de linguagem do TypeScript, que você instala uma única vez. Salve o arquivo, abra o painel "Terminal", execute esta linha e reinicie o OpenDevelop:

```bash
npm install -g typescript
```

Sem o servidor, o editor apenas colore o texto. Nesse caso, pule a próxima etapa.

## 3. Deixar o compilador encontrar um erro {#type}

Adicione o número 7 à lista words. O editor marca um erro no lugar em que words é passado para longest, porque a função só aceita textos. Remova o número de novo.

Depois marque esta etapa como concluída.

## 4. Executar o programa {#run}

Pressione F5. A primeira compilação baixa o compilador do TypeScript com o npm, por isso demora mais. O programa mostra apple no painel "Saída".

## 5. Parar em um ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com return para definir um ponto de interrupção e pressione F5. O programa para ali e o painel "Variáveis Locais" ("Exibir > Depurar > Variáveis Locais") mostra list. F5 continua.

## Saiba mais {#read-more}

- [Projetos e soluções](../projects.md#node-projects)
- [Depuração](../debugging.md)
