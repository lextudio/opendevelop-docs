<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Escreva um suplemento simples

Adicione um comando seu ao menu "Ferramentas" do OpenDevelop.

Este é o guia passo a passo **Escreva um suplemento simples** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Crie o projeto do suplemento {#create}

Escolha "OpenDevelop Extension", digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Veja o comando {#look}

Abra HelloCommand.cs pelo painel "Projetos". \[Contribution\] informa à compilação que a classe acrescenta algo ao IDE. CommandConfiguration tem o nome do comando e o menu dele. ExecuteCommandAsync é executado quando o usuário o escolhe.

## 3. Mude a mensagem {#change}

Em ExecuteCommandAsync, substitua "Hello from" por um texto seu.

## 4. Experimente o suplemento {#run}

Pressione F5. Um segundo OpenDevelop é iniciado com seu suplemento e com configurações próprias. Escolha seu comando no menu "Ferramentas" dele.

Botão no IDE: **Iniciar depuração**

## 5. Depure o suplemento {#breakpoint}

Clique na margem à esquerda da linha que começa com "string document" para definir um ponto de interrupção e escolha seu comando novamente no segundo OpenDevelop. O primeiro mostra onde ele parou.

## 6. Continue {#more}

O guia mostra como adicionar janelas de ferramentas, opções, funções do editor e textos em vários idiomas, e como publicar seu suplemento.

[Abrir o guia](../../../extensibility/getting-started.md)
