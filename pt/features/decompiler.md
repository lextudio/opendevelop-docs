---
title: 'Descompilador e depurador .NET gratuito para Windows, macOS e Linux'
description: Abra uma DLL ou um pacote NuGet como um projeto C# só de leitura, navegue pelos respetivos tipos e depure o código descompilado com pontos de interrupção. Gratuito e de código aberto.
---

# Descompilar e depurar uma biblioteca .NET

Abra uma biblioteca compilada no OpenDevelop e ela torna-se um projeto C# só de leitura junto aos seus. Lê-o com o mesmo editor, pesquisa-o com os mesmos comandos e para nele com o mesmo depurador. O descompilador é o motor do [ILSpy](https://github.com/icsharpcode/ILSpy).

![O programa está parado num ponto de interrupção no código descompilado do Newtonsoft.Json, com os respetivos tipos à esquerda e as variáveis em baixo](../../features/images/decompiled-debugging.jpg)

Esta página refere-se à 6.0.0 e posteriores.

## Abrir uma DLL como projeto {#open}

Escolha **Ficheiro > Abrir > Assemblagem** e selecione um `.dll`, um `.exe` ou um pacote NuGet. Não precisa de solução e não há nada para exportar nem configurar. A assemblagem aparece no painel **Projetos**.

Aí vê os respetivos espaços de nomes, tipos e membros, com os tipos base e os tipos derivados de cada tipo. Faça duplo clique num para abrir o respetivo código.

[Ler uma assemblagem sem o código-fonte](../manual/assemblies.md) apresenta os passos.

## Depurar código de que não tem o código-fonte {#debug}

Quando o programa parar, abra uma moldura de uma biblioteca na janela **Pilha de chamadas**. O OpenDevelop descompila a biblioteca e mostra a instrução em execução. A partir daí, funciona como no seu próprio código:

- Defina pontos de interrupção no ficheiro descompilado. São atingidos novamente da próxima vez que arrancar o programa.
- Execute as instruções passo a passo.
- Veja as variáveis locais.

Se o depurador encontrar os símbolos e o código-fonte originais da biblioteca, mostra esses. [Depurar código sem código-fonte](../manual/debugging.md#decompiled-code) diz como, e o que fazer quando nenhum código se abre.

## Utilizar o resto do IDE {#in-the-ide}

- **Ir para a definição** num tipo de uma biblioteca abre o respetivo código.
- **Localizar referências** vai do seu código para uma assemblagem aberta, e de volta.
- **Analisar** mostra onde um tipo ou membro é utilizado.
- **Mostrar IL** abre o IL, também com as instruções C# entre as instruções.
- **Guardar como projeto C#** escreve o código numa pasta.

A pesquisa, as tabelas de metadados, os recursos e a comparação de duas assemblagens do descompilador também lá estão. Se conhece o ILSpy, consulte [Utilizar o OpenDevelop como substituto do ILSpy](../manual/ilspy.md).

## Convém saber {#good-to-know}

- O código é criado a partir do ficheiro compilado. Pode ter um aspeto diferente do código-fonte original, e um projeto guardado pode não compilar sem alterações.
- Uma biblioteca grande demora quando a depura pela primeira vez. A biblioteca principal do .NET demorou 20 a 25 segundos no meu computador.
- Os programas para .NET Framework podem ser lidos, mas não depurados.

Experimentei isto em macOS e Linux, sobretudo através da automação do IDE, e os programadores experimentaram a depuração em Windows. As páginas do manual dizem o que não foi experimentado.

A seguir: [instale o OpenDevelop](../manual/installation.md).
