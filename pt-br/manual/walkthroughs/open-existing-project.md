<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Abrir um projeto que você já tem

Traga uma solução ou uma pasta de outro editor; depois compile e execute.

Este é o guia passo a passo **Abrir um projeto que você já tem** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abrir o projeto {#open}

Escolha uma solução (.sln ou .slnx) ou um arquivo de projeto. O OpenDevelop trabalha com projetos no estilo SDK: a primeira linha deles indica um Sdk. Projetos mais antigos precisam ser convertidos antes.

Botão no IDE: **Abrir Projeto/Solução**

## 2. Decidir se você confia nele {#trust}

Compilar um projeto pode executar código da pasta dele, por isso o OpenDevelop pergunta antes. Escolha "Confiar na Pasta" se você souber de onde vem o código. No Modo Restrito você pode ler e editar, mas não compilar nem executar. "Ferramentas > Confiança do Workspace" permite mudar sua decisão. Depois marque esta etapa como concluída.

## 3. Compilar {#build}

Pressione F8. Se algo estiver errado, o painel "Lista de Erros" mostra; clique duas vezes em um item para ir até o local. Se o .NET SDK estiver faltando ou não for o certo, escolha outro em "Ferramentas > Opções > .NET SDK". Depois marque esta etapa como concluída.

## 4. Execute {#run}

Se a solução tiver vários programas, clique com o botão direito no que deve ser iniciado, no painel "Projetos", e escolha "Definir como projeto de inicialização". Depois pressione F5.

Botão no IDE: **Iniciar depuração**

## 5. Ou abrir uma pasta {#folder}

"Arquivo > Abrir > Abrir Pasta" abre uma pasta sem solução, como fazem outros editores. O painel "Projetos" mostra os arquivos dela, e um programa Node.js ou uma página da Web em .vscode/launch.json pode ser iniciado. Depois marque esta etapa como concluída.

## 6. Continue {#more}

O manual traz mais informações sobre soluções, pastas e projetos mais antigos.

[Abrir o manual](../projects.md)

## Saiba mais {#read-more}

- [Seu primeiro projeto](../first-project.md)
- [Why OpenDevelop asks whether you trust a folder](../../../manual/workspace-trust.md)
- [The .NET runtime and the .NET SDK](../../../manual/dotnet-sdks.md)
