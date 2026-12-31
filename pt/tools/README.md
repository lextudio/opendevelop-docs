---
title: 'Ferramentas do OpenDevelop: aplicações autónomas criadas a partir do IDE'
description: O OpenWharf, o OpenDecompile e o OpenProbe são aplicações de finalidade única que executam uma extensão do OpenDevelop sem o IDE. Esta página diz o que é cada uma e em que estado está.
---

# Ferramentas autónomas {#standalone-tools}

O OpenWharf, o OpenDecompile e o OpenProbe são pequenas aplicações para uma tarefa cada. Cada uma é um suplemento do OpenDevelop que também se carrega no IDE, arrancado isoladamente, com nome e ícone próprios e apenas as janelas de que precisa. Não precisa do IDE, e as aplicações não partilham definições com ele.

| Aplicação | O que faz |
|---|---|
| [OpenWharf](openwharf.md) | Gerir contentores, imagens, volumes e redes, e editar ficheiros Dockerfile e Compose |
| [OpenDecompile](opendecompile.md) | Abrir assemblagens .NET e lê-las como C#, como no ILSpy |
| [OpenProbe](openprobe.md) | Criar o perfil de um programa .NET, obter instantâneos da heap e despejos de memória, e abrir capturas |

## Estado destas aplicações {#state-of-these-apps}

Estas aplicações são novas, e só as executei localmente:

- Foram compiladas e experimentadas apenas em macOS com Apple silicon. O Windows e o Linux não foram experimentados.
- Nenhum lançamento as compila ainda, e não há nada para transferir. Esta página o indicará quando isso mudar.
- Uma compilação tem cerca de 180 a 200 MB descompactada, porque cada aplicação leva o seu próprio runtime .NET. Compactada, tem cerca de 50 MB.

As mesmas funcionalidades estão no OpenDevelop 6.0, como suplementos. As páginas [Realce e conclusão de Dockerfile](../manual/dockerfile.md), [Utilizar o OpenDevelop como substituto do ILSpy](../manual/ilspy.md) e [Suplementos adicionais](../manual/extra-addins.md) descrevem-nas aí.

## Como são feitas {#how-they-are-made}

Uma aplicação deste tipo é a janela e o carregador de suplementos do OpenDevelop com um ficheiro de produto, que indica a aplicação, o ícone e as partes do IDE que mostra. As funcionalidades vêm da extensão, a mesma que o IDE carrega. A conceção está em [keystone-shell.md](https://github.com/lextudio/OpenDevelop/blob/master/doc/technotes/keystone-shell.md) e é experimental. A caixa Acerca de de cada aplicação indica o OpenDevelop como seu anfitrião.
