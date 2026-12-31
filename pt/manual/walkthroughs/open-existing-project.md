<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Abrir um projeto que já tem

Traga uma solução ou uma pasta de outro editor; depois compile e execute.

Este é o guia passo a passo **Abrir um projeto que já tem** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir o projeto {#open}

Escolha uma solução (.sln ou .slnx) ou um ficheiro de projeto. O OpenDevelop trabalha com projetos do estilo SDK: a primeira linha deles indica um Sdk. Os projetos mais antigos têm de ser convertidos primeiro.

Botão no IDE: **Abrir Projeto/Solução**

## 2. Decidir se confia nele {#trust}

Compilar um projeto pode executar código da pasta dele, por isso o OpenDevelop pergunta primeiro. Escolha "Confiar na pasta" se souber de onde vem o código. No Modo restrito pode ler e editar, mas não compilar nem executar. "Ferramentas > Confiança na área de trabalho" permite mudar a sua decisão. Depois marque este passo como concluído.

## 3. Compilar {#build}

Prima F8. Se algo estiver errado, aparece no painel "Lista de erros"; faça duplo clique numa entrada para ir para o local. Se o .NET SDK faltar ou não for o certo, escolha outro em "Ferramentas > Opções > .NET SDK". Depois marque este passo como concluído.

## 4. Executar {#run}

Se a solução tiver vários programas, clique com o botão direito no que quer iniciar, no painel "Projetos", e escolha "Definir como projeto de arranque". Depois prima F5.

Botão no IDE: **Iniciar depuração**

## 5. Ou abrir uma pasta {#folder}

"Ficheiro > Abrir > Abrir pasta" abre uma pasta sem solução, como fazem outros editores. O painel "Projetos" mostra os ficheiros dela, e um programa Node.js ou uma página Web em .vscode/launch.json pode ser iniciado. Depois marque este passo como concluído.

## 6. Continuar {#more}

O manual diz mais sobre soluções, pastas e projetos mais antigos.

[Abrir o manual](../projects.md)

## Saber mais {#read-more}

- [O seu primeiro projeto](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
