---
title: 'Descompilador e depurador .NET gratuito para Windows, macOS e Linux'
description: Abra uma DLL ou um pacote NuGet como um projeto C# somente leitura, navegue pelos tipos e depure o código descompilado com pontos de interrupção. Gratuito e de código aberto.
---

# Descompilar e depurar uma biblioteca .NET

Abra uma biblioteca compilada no OpenDevelop e ela se torna um projeto C# somente leitura ao lado do seu. Você a lê com o mesmo editor, pesquisa nela com os mesmos comandos e para nela com o mesmo depurador. O descompilador é o mecanismo do [ILSpy](https://github.com/icsharpcode/ILSpy).

![O programa está parado em um ponto de interrupção no código descompilado do Newtonsoft.Json, com os tipos à esquerda e as variáveis abaixo](../../features/images/decompiled-debugging.jpg)

Esta página trata da versão 6.0.0 e posteriores.

## Abrir uma DLL como projeto {#open}

Escolha **Arquivo > Abrir > Assembly...** e selecione um `.dll`, um `.exe` ou um pacote NuGet. Você não precisa de solução, e não há nada para exportar nem configurar. O assembly aparece no painel **Projetos**.

Ali você vê os namespaces, os tipos e os membros dele, com os tipos base e os tipos derivados de cada tipo. Clique duas vezes em um para abrir o código.

[Ler um assembly sem o código-fonte](../manual/assemblies.md) tem os passos.

## Depurar código para o qual você não tem o código-fonte {#debug}

Quando o seu programa parar, abra um quadro de uma biblioteca na janela **Pilha de chamadas**. O OpenDevelop descompila a biblioteca e mostra a instrução que está sendo executada. A partir daí, funciona como no seu próprio código:

- Defina pontos de interrupção no arquivo descompilado. Eles são atingidos novamente na próxima vez que você iniciar o programa.
- Execute as instruções passo a passo.
- Examine as variáveis locais.

Se o depurador encontrar os símbolos e o código-fonte originais da biblioteca, ele mostra esses. [Depurar código sem código-fonte](../manual/debugging.md#decompiled-code) diz como, e o que fazer quando nenhum código é aberto.

## Usar o restante do IDE {#in-the-ide}

- **Ir para definição** em um tipo de uma biblioteca abre o código dele.
- **Localizar Referências** vai do seu código para um assembly aberto, e de volta.
- **Analisar** mostra onde um tipo ou membro é usado.
- **Mostrar IL** abre o IL, também com as instruções C# entre as instruções IL.
- **Salvar como projeto C#...** grava o código em uma pasta.

A pesquisa do descompilador, as tabelas de metadados, os recursos e a comparação de dois assemblies também estão lá. Se você conhece o ILSpy, consulte [Usar o OpenDevelop no lugar do ILSpy](../manual/ilspy.md).

## Bom saber {#good-to-know}

- O código é gerado a partir do arquivo compilado. Ele pode ter aparência diferente do código-fonte original, e um projeto salvo pode não compilar sem alterações.
- Uma biblioteca grande demora quando você a depura pela primeira vez. A biblioteca principal do .NET levou de 20 a 25 segundos no meu computador.
- Programas para .NET Framework podem ser lidos, mas não depurados.

Testei isto no macOS e no Linux, principalmente por meio da automação do IDE, e os desenvolvedores testaram a depuração no Windows. As páginas do manual dizem o que não foi testado.

A seguir: [instalar o OpenDevelop](../manual/installation.md).
