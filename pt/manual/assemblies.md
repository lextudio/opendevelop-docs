# Ler uma assemblagem sem o código-fonte {#browse-an-assembly}

<a id="浏览程序集"></a><a id="瀏覽組件"></a>

O OpenDevelop mostra um programa ou biblioteca .NET compilado como código C#. Utilize-o para ver como funciona uma biblioteca que usa, ou para examinar um programa que compilou. O descompilador é o motor do [ILSpy](https://github.com/icsharpcode/ILSpy).

Uma assemblagem abre-se como um projeto só de leitura no painel **Projetos**. O painel **Assemblagens** das versões anteriores já não existe. Para mais funções do descompilador, como **Analisar**, as tabelas de metadados e a comparação, consulte [Utilizar o OpenDevelop como substituto do ILSpy](ilspy.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Ver código sem ter o código-fonte](walkthroughs/code-without-source.md).
<!-- /walkthroughs -->

## Abrir uma assemblagem {#open-an-assembly}

1. Escolha **Ficheiro > Abrir > Assemblagem**.
2. Selecione um ou mais ficheiros `.dll` ou `.exe`, um pacote NuGet (`.nupkg`) ou um programa publicado como ficheiro único.

Não precisa de uma solução para isto. Se houver uma aberta, a assemblagem aparece junto aos respetivos projetos.

Um pacote pode conter a mesma biblioteca para várias versões do .NET. O OpenDevelop pergunta então quais são as **Assemblagens a abrir**, e a do .NET mais recente já está selecionada. Se abrir duas delas, ambas têm o mesmo nome no painel **Projetos**; as primeiras linhas de cada ficheiro dizem de qual delas vem.

### Outras formas de entrar {#other-ways-in}

- **Ficheiro > Abrir > Abrir a partir de um processo em execução** apresenta os programas .NET em execução na sua conta. Selecione um para ver as respetivas assemblagens e adicione as que quiser, ou escolha **Adicionar assemblagem de entrada**.
- **Ficheiro > Abrir > Abrir assemblagem a partir da GAC** só existe em Windows.
- **Ir para a definição** num tipo ou membro de uma biblioteca abre o respetivo código quando não há código-fonte.
- Enquanto depura, abra uma moldura sem código-fonte. Consulte [Depurar código sem código-fonte](debugging.md#decompiled-code).

As assemblagens que abriu você mesmo voltam a abrir-se no arranque seguinte. As que o OpenDevelop abriu para uma definição não. Para fechar uma, clique nela com o botão direito no painel **Projetos** e escolha **Fechar**.

## Encontrar um tipo ou um membro {#find-a-type}

Expanda a assemblagem no painel **Projetos** para ver os respetivos espaços de nomes. Expanda um espaço de nomes para ver os seus tipos, e um tipo para ver os seus membros. Um tipo também tem **Tipos base** e, se outros tipos puderem derivar dele, **Tipos derivados**.

- Clique uma vez num tipo ou membro para ver em que ficheiro está o código. A pasta **Código-fonte** abre-se e uma moldura assinala o ficheiro. O que clicou permanece selecionado e não se abre nenhum ficheiro.
- Faça duplo clique num tipo ou membro para abrir o respetivo código na linha certa.
- Clique nele com o botão direito e escolha **Mostrar no código-fonte** para ir até ao ficheiro no painel. O mesmo menu tem **Analisar**, **Descompilar num novo separador** e **Guardar código**.

A pasta **Código-fonte** tem todos os ficheiros C# da assemblagem, um por tipo, e está inicialmente fechada. O ficheiro que tem no editor também está assinalado aí.

<a id="the-toolbar"></a>

## Ler o código {#read-the-code}

Abra um tipo, ou um ficheiro em **Código-fonte**. O respetivo separador tem um cadeado e **[decompiled]** a seguir ao nome. Pode ler e copiar o código, mas não o alterar.

As primeiras linhas dizem de onde vem o código: a assemblagem e a respetiva versão, o ficheiro ou o pacote, e as versões do motor do descompilador e do OpenDevelop. Quando a assemblagem tem um PDB, as variáveis locais mantêm os nomes do código-fonte.

- **Ir para a definição** e **Localizar referências** funcionam como no seu próprio código. **Localizar referências** também vai entre o seu código e uma assemblagem aberta, em ambos os sentidos.
- **Localizar símbolos base** e **Localizar símbolos derivados** apresentam os tipos acima e abaixo de um tipo.
- **Pesquisar no Microsoft Docs** abre a documentação de um tipo ou membro .NET no seu browser.
- **Mostrar IL** abre o [IL](ilspy.md#read-il) de um tipo ou método.

Estes itens estão no menu que um clique com o botão direito num nome abre. Da primeira vez, o menu pode não ter **Ir para a definição**, **Localizar referências** e os dois seguintes, porque o OpenDevelop ainda está a procurar o nome. Abra o menu novamente.

## Guardar como projeto {#save-as-a-project}

Clique na assemblagem com o botão direito no painel **Projetos**, escolha **Guardar como projeto C#** e selecione uma pasta. O OpenDevelop cria nela uma pasta com o nome da assemblagem. Se essa pasta existir e não estiver vazia, nada é guardado. Para guardar várias assemblagens em conjunto, selecione-as e escolha **Guardar como solução**.

Uma mensagem indica quantas partes não puderam ser descompiladas. Os recursos também são guardados, e o XAML compilado volta a ser ficheiros `.xaml`.

O código guardado é um ponto de partida e pode não compilar sem alterações. O projeto de uma biblioteca .NET Standard pode referir ficheiros do runtime .NET no seu computador. Se não compilar, substitua essas referências pelos pacotes NuGet que a biblioteca utiliza.
<!-- RECHECK in 6.0.0: task 479, Serilog 4.4.2 (netstandard2.0). Remove the last two sentences when it builds. -->

## Opções {#options}

**Ferramentas > Opções > Descompilador** define a versão de C# e o estilo do código. Depois de **OK**, as assemblagens abertas são descompiladas novamente. Consulte [as opções do descompilador](ilspy.md#options).

Desmarque **Descompilar código sem símbolos durante a depuração** se não quiser código descompilado durante uma sessão de depuração.

## Experimentado e não experimentado {#tried-and-not-tried}

Experimentei estes passos em macOS e Linux com o Newtonsoft.Json, o Serilog, as bibliotecas do .NET e programas meus, sobretudo através da automação do IDE. Em Windows, os programadores experimentaram abrir a partir da GAC e de um processo em execução.

Experimentei os tipos e membros no painel **Projetos** com o Newtonsoft.Json numa versão de teste da 6.0.0 em macOS, através da automação, não com um rato real.
