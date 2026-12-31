<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Escrever um programa em TypeScript

Crie, execute e depure um programa para o Node.js. O Node.js tem de estar instalado.

Este é o guia passo a passo **Escrever um programa em TypeScript** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar um programa {#create}

Escolha "Ficheiro > Novo > Solução". Na janela, escolha "Node Project", defina a linguagem como TypeScript, introduza um nome e crie a solução.

## 2. Escrever o programa {#write}

Abra index.ts na pasta src e substitua o texto por estas linhas:

```typescript
const words = ["pear", "apple", "fig"];

function longest(list: string[]): string {
    return list.reduce((a, b) => (b.length > a.length ? b : a));
}

console.log(longest(words));
```

O preenchimento de nomes e as marcas de erro vêm do servidor de linguagem do TypeScript, que se instala uma única vez. Guarde o ficheiro, abra o painel "Terminal", execute esta linha e reinicie o OpenDevelop:

```bash
npm install -g typescript
```

Sem o servidor, o editor apenas colore o texto. Nesse caso, salte o passo seguinte.

## 3. Deixar o compilador encontrar um erro {#type}

Adicione o número 7 à lista words. O editor assinala um erro no local onde words é passado a longest, porque a função só aceita textos. Volte a retirar o número.

Depois marque este passo como concluído.

## 4. Executar o programa {#run}

Prima F5. A primeira compilação transfere o compilador de TypeScript com o npm, por isso demora mais. O programa mostra apple no painel "Saída".

## 5. Parar num ponto de interrupção {#breakpoint}

Clique na margem à esquerda da linha com return para definir um ponto de interrupção e prima F5. O programa para aí e o painel "Variáveis locais" ("Ver > Depurar > Variáveis locais") mostra list. F5 continua.

## Saber mais {#read-more}

- [Projetos e soluções](../projects.md#node-projects)
- [Depuração](../debugging.md)
