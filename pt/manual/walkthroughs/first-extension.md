<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Escrever um suplemento simples

Adicione um comando seu ao menu "Ferramentas" do OpenDevelop.

Este é o guia passo a passo **Escrever um suplemento simples** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar o projeto do suplemento {#create}

Escolha "OpenDevelop Extension", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Ver o comando {#look}

Abra HelloCommand.cs a partir do painel "Projetos". \[Contribution\] indica à compilação que a classe acrescenta algo ao IDE. CommandConfiguration tem o nome do comando e o respetivo menu. ExecuteCommandAsync é executado quando o utilizador o escolhe.

## 3. Mudar a mensagem {#change}

Em ExecuteCommandAsync, substitua "Hello from" por um texto seu.

## 4. Experimentar o suplemento {#run}

Prima F5. Arranca um segundo OpenDevelop com o seu suplemento e com definições próprias. Escolha o seu comando no menu "Ferramentas" dele.

Botão no IDE: **Iniciar depuração**

## 5. Depurar o suplemento {#breakpoint}

Clique na margem à esquerda da linha que começa por "string document" para definir um ponto de interrupção e escolha de novo o seu comando no segundo OpenDevelop. O primeiro mostra onde parou.

## 6. Continuar {#more}

O guia mostra como adicionar janelas de ferramentas, opções, funções do editor e textos em vários idiomas, e como publicar o seu suplemento.

[Abrir o guia](../../../extensibility/getting-started.md)
