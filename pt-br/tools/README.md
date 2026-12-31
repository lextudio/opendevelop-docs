---
title: 'Ferramentas do OpenDevelop: aplicativos independentes construídos sobre o IDE'
description: OpenWharf, OpenDecompile e OpenProbe são aplicativos de finalidade única que executam uma extensão do OpenDevelop sem o IDE. Esta página diz o que cada um é e em que estado está.
---

# Ferramentas independentes {#standalone-tools}

OpenWharf, OpenDecompile e OpenProbe são pequenos aplicativos para uma tarefa cada. Cada um é um suplemento do OpenDevelop que também é carregado no IDE, iniciado sozinho, com nome e ícone próprios e apenas as janelas de que precisa. Você não precisa do IDE, e os aplicativos não compartilham configurações com ele.

| Aplicativo | O que faz |
|---|---|
| [OpenWharf](openwharf.md) | Gerenciar contêineres, imagens, volumes e redes, e editar arquivos Dockerfile e Compose |
| [OpenDecompile](opendecompile.md) | Abrir assemblies .NET e lê-los como C#, como no ILSpy |
| [OpenProbe](openprobe.md) | Criar perfil de um programa .NET, tirar instantâneos do heap e despejos de memória e abrir capturas |

## Estado desses aplicativos {#state-of-these-apps}

Esses aplicativos são novos, e eu só os executei localmente:

- Eles foram compilados e testados apenas no macOS com Apple silicon. O Windows e o Linux não foram testados.
- Nenhum lançamento os compila ainda, e não há nada para baixar. Esta página dirá quando isso mudar.
- Uma compilação tem cerca de 180 a 200 MB descompactada, porque cada aplicativo carrega o próprio runtime do .NET. Compactada, tem cerca de 50 MB.

Os mesmos recursos estão no OpenDevelop 6.0, como suplementos. As páginas [Destaque e conclusão de Dockerfile](../manual/dockerfile.md), [Usar o OpenDevelop no lugar do ILSpy](../manual/ilspy.md) e [Suplementos extras](../manual/extra-addins.md) os descrevem ali.

## Como são feitos {#how-they-are-made}

Um aplicativo desse tipo é a janela e o carregador de suplementos do OpenDevelop com um arquivo de produto, que nomeia o aplicativo, o ícone dele e as partes do IDE que ele mostra. Os recursos vêm da extensão, a mesma que o IDE carrega. O projeto está em [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) e é experimental. A caixa Sobre de cada aplicativo nomeia o OpenDevelop como seu host.
