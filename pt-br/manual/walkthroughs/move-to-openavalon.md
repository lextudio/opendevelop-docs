<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Executar um programa WPF ou Windows Forms em todos os sistemas

Leve um programa do WPF ou do Windows Forms da Microsoft para o OpenAvalon. Em muitos programas, basta uma linha.

Este é o guia passo a passo **Executar um programa WPF ou Windows Forms em todos os sistemas** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Preparar o programa {#prepare}

Faça o commit do seu trabalho, para poder voltar atrás. O projeto precisa ser no estilo SDK e ter como destino o .NET 10 ou o .NET 11. Se o programa for mais antigo, atualize-o primeiro no Windows e verifique se ele ainda funciona. Depois marque esta etapa como concluída.

## 2. Alterar uma linha {#line}

Abra a solução. No painel "Projetos", clique com o botão direito no projeto e escolha "Editar Arquivo de Projeto". Substitua a primeira linha por esta, não altere mais nada e salve o arquivo:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.245">
```

## 3. Compilar {#build}

Pressione Ctrl+Shift+B. A primeira compilação baixa o OpenAvalon. Seu XAML e seu código ficam como estão. Se a compilação indicar um erro, procure-o no guia da última etapa. Depois marque esta etapa como concluída.

## 4. Ver o design {#design}

Abra uma janela ou um formulário. O modo de design o mostra, também no macOS e no Linux. Depois marque esta etapa como concluída.

## 5. Executar o programa {#run}

Pressione F5 e teste cada janela. Se puder, teste o programa também em um segundo sistema.

Botão no IDE: **Iniciar depuração**

## 6. Continue {#more}

O guia lista o que dá mais trabalho, como as chamadas ao próprio Windows e os controles de outras empresas.

[Abrir o guia](../../ui-framework/migrating.md)

## Saiba mais {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
