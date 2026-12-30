<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Publicar uma aplicação OpenAvalon

Crie um pacote do seu programa que outras pessoas possam instalar.

Este é o guia passo a passo **Publicar uma aplicação OpenAvalon** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir ou criar o programa {#create}

Abra o seu projeto OpenAvalon, ou escolha Ficheiro > Novo > Solução e depois "OpenAvalon WPF Application".

## 2. Verificar que funciona {#run}

Prima F5 e experimente o programa. Depois feche-o.

## 3. Iniciar o assistente {#wizard}

Selecione o projeto no painel "Projetos" e prima este botão, ou clique com o botão direito no projeto e escolha "Publicar". Escolha o que os outros recebem: um pacote .msix é criado no Windows, um .app ou .dmg no macOS, um pacote .deb no Linux e no macOS.

Botão no IDE: **Publicar**

## 4. Descrever a aplicação {#about}

Introduza o nome, o ID da aplicação e a versão. O ID mantém-se igual em todas as versões, por exemplo com.example.myapp. Estes valores são guardados no ficheiro de projeto. Para um pacote Linux, introduza também o responsável pela manutenção.

## 5. Decidir sobre a assinatura {#sign}

Um pacote assinado é instalado sem aviso. Para isso precisa de um certificado para Windows, ou de um Developer ID da Apple para macOS. Pode omitir a assinatura enquanto experimenta o assistente.

## 6. Obter o pacote {#result}

A última página compila o pacote. "Mostrar na pasta" leva ao ficheiro. A página mostra também o comando, que pode usar nos seus próprios scripts.

## 7. Experimentar noutro computador {#try}

Instale o pacote num computador sem o .NET SDK. Antes de voltar a publicar, aumente a versão.

## Saber mais {#read-more}

- [Publish a program](../../../manual/publishing.md)
