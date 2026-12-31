<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Executar um programa WPF ou Windows Forms em todos os sistemas

Passe um programa do WPF ou do Windows Forms da Microsoft para o OpenAvalon. Em muitos programas, basta uma linha.

Este é o guia passo a passo **Executar um programa WPF ou Windows Forms em todos os sistemas** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Preparar o programa {#prepare}

Faça o commit do seu trabalho, para poder voltar atrás. O projeto tem de ser do estilo SDK e ter como destino o .NET 10 ou o .NET 11. Se o programa for mais antigo, atualize-o primeiro no Windows e verifique se ainda funciona. Depois marque este passo como concluído.

## 2. Alterar uma linha {#line}

Abra a solução. No painel "Projetos", clique com o botão direito no projeto e escolha "Editar ficheiro de projeto". Substitua a primeira linha por esta, não altere mais nada e guarde o ficheiro:

```xml
<Project Sdk="OpenAvalon.Sdk/12.0.0-preview.243">
```

## 3. Compilar {#build}

Prima Ctrl+Shift+B. A primeira compilação transfere o OpenAvalon. O seu XAML e o seu código ficam como estão. Se a compilação indicar um erro, procure-o no guia do último passo. Depois marque este passo como concluído.

## 4. Ver o design {#design}

Abra uma janela ou um formulário. A vista de design mostra-o, também em macOS e Linux. Depois marque este passo como concluído.

## 5. Executar o programa {#run}

Prima F5 e experimente cada janela. Se puder, experimente o programa também num segundo sistema.

Botão no IDE: **Iniciar depuração**

## 6. Continuar {#more}

O guia indica o que dá mais trabalho, como as chamadas ao próprio Windows e os controlos de outras empresas.

[Abrir o guia](../../ui-framework/migrating.md)

## Saber mais {#read-more}

- [OpenAvalon](../../ui-framework/openavalon.md)
