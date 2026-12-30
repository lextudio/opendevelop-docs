<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Publique um aplicativo OpenAvalon

Crie um pacote do seu programa que outras pessoas possam instalar.

Este é o guia passo a passo **Publique um aplicativo OpenAvalon** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abra ou crie o programa {#create}

Abra seu projeto OpenAvalon, ou escolha Arquivo > Novo > Solução e depois "OpenAvalon WPF Application".

## 2. Veja se funciona {#run}

Pressione F5 e experimente o programa. Depois feche-o.

## 3. Inicie o assistente {#wizard}

Selecione o projeto no painel "Projetos" e pressione este botão, ou clique com o botão direito no projeto e escolha "Publicar". Escolha o que os outros recebem: um pacote .msix é gerado no Windows, um .app ou .dmg no macOS, um pacote .deb no Linux e no macOS.

Botão no IDE: **Publicar**

## 4. Descreva o aplicativo {#about}

Digite o nome, o ID do aplicativo e a versão. O ID permanece o mesmo em todas as versões, por exemplo com.example.myapp. Esses valores são salvos no arquivo de projeto. Para um pacote Linux, digite também o mantenedor.

## 5. Decida sobre a assinatura {#sign}

Um pacote assinado é instalado sem aviso. Para isso você precisa de um certificado para Windows, ou de um Developer ID da Apple para macOS. Você pode deixar a assinatura de fora enquanto experimenta o assistente.

## 6. Obtenha o pacote {#result}

A última página compila o pacote. "Mostrar na pasta" leva ao arquivo. A página também mostra o comando, que você pode usar nos seus próprios scripts.

## 7. Experimente em outro computador {#try}

Instale o pacote em um computador sem o .NET SDK. Antes de publicar de novo, aumente a versão.

## Saiba mais {#read-more}

- [Publish a program](../../../manual/publishing.md)
