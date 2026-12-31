# Traduzir muitos ficheiros em conjunto

Um projeto de tradução reúne todos os ficheiros com textos numa única área de trabalho. Vê todos os textos de uma língua numa lista, com o ficheiro em que estão, e os mesmos termos são utilizados em todo o lado. O próprio OpenDevelop é traduzido com um. Para editar um único ficheiro, consulte [Traduzir ficheiros .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Traduzir um programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Traduzir o OpenDevelop {#translate-opendevelop}

1. Obtenha o código-fonte: clone `https://github.com/lextudio/OpenDevelop`.
2. Escolha **Ficheiro > Abrir > Projeto/Solução** e abra aí `translations/OpenDevelop.transproj`. Não precisa de compilar o OpenDevelop.
3. Um separador apresenta as línguas e os ficheiros, e até onde vai cada um. Se não se abrir por si, clique com o botão direito no projeto no painel **Projetos** e escolha **Traduzir**.
4. Escolha **Abrir** junto à sua língua.
5. Verifique o seu nome por cima da lista, na caixa com a imagem de uma pessoa. Vem da sua conta GitHub quando tem sessão iniciada, ou caso contrário das suas definições do Git, e pode escrever outro. É escrito nos ficheiros de tradução com o que traduzir ou rever, pelo que todos o podem ler.
6. Selecione um texto e leia o original e a tradução nas duas caixas grandes abaixo da lista. Corrija a tradução se estiver errada. Depois prima Ctrl+Enter, ou escolha **Revisto, seguinte**: marca o texto como revisto e passa ao seguinte. Para deixar um texto para outra pessoa, prima Ctrl+Shift+Enter ou escolha **Ignorar**.
7. Guarde com **Ficheiro > Guardar tudo**. Isto escreve o ficheiro de tradução da sua língua, como `translations/xliff/fr.xlf`.
8. Faça commit deste ficheiro com o Git, e de `translations/OpenDevelop.tbx` se alterou termos, e abra um pull request.

Os ficheiros que o OpenDevelop lê são criados a partir dos ficheiros de tradução quando é compilado, pelo que não há mais nada a alterar. Os textos em inglês estão em `StringResources.resx` e nos ficheiros `string-resources.json` dos suplementos.

Não precisa de concluir uma língua. Um pull request com alguns textos revistos também ajuda. Quando abrir novamente o projeto, o Tradutor mostra a língua, os filtros e o texto onde parou.

### Se não utiliza o Git {#if-you-do-not-use-git}

*Ainda não experimentado: abrir o projeto a partir de um ficheiro ZIP extraído no IDE. Compilá-lo dessa forma funcionou.*

O Git e um pull request são a forma que recomendamos: vemos exatamente o que alterou e o seu nome fica no histórico. Se não utiliza o Git, pode antes enviar o ficheiro:

1. Em vez do passo 1, transfira o [código-fonte como ficheiro ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) e extraia-o.
2. Faça os passos 2 a 7.
3. Coloque o ficheiro de tradução da sua língua num ficheiro ZIP. O GitHub não aceita ficheiros `.xlf` tal como estão.
4. Anexe o ficheiro ZIP a um comentário no [issue da sua língua](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) e indique em que dia transferiu o código-fonte. Nós adicionamos as suas alterações por si.

Envie o ficheiro pouco depois de ter transferido o código-fonte. Quanto mais esperar, mais textos terão mudado entretanto.

## Encontrar em que trabalhar {#find-what-to-work-on}

- **Comece aqui** mostra apenas os textos que os utilizadores mais veem, como o menu principal e a Página inicial. É uma boa primeira ronda.
- **Ocultar as revistas** deixa de fora o que está feito. Funciona em conjunto com os outros filtros.
- A primeira caixa mostra apenas alguns dos textos, como os sem tradução ou com um problema.
- **Não revisto** na primeira caixa mostra as traduções que ainda ninguém verificou.
- A segunda caixa mostra apenas os textos de um ficheiro.
- **Idioma de referência** mostra outra língua junto ao original.

## Ver se uma tradução se adequa {#see-whether-a-translation-fits}

Um texto curto pode muitas vezes ser traduzido de várias formas. Abaixo da lista vê o que ajuda a decidir:

- **Onde aparece** indica os locais do texto no programa, até três.
- Um texto de um menu é mostrado no respetivo menu, com as traduções dos itens à volta. Uma tecla de acesso que o menu tenha mais de uma vez é assinalada. Clique num item para ir para o respetivo texto.
- Um diagrama mostra textos relacionados: os com o mesmo original ou semelhante, com o mesmo termo ou da mesma área. Aponte para um cartão para ver como está relacionado e clique nele para ir até lá. A seta na barra de ferramentas volta atrás. O botão **Mostrar como diagrama** alterna entre o diagrama e uma lista.

Uma parte que nada tenha para mostrar num texto fica oculta. O botão **Detalhes da entrada selecionada** na barra de ferramentas oculta tudo e mostra-o novamente.

Alguns textos têm uma tecla de acesso, como `&Open`, ou um marcador de posição, como `{0}`. Deixe o rato sobre a caixa do original ou da tradução para ler o que fazer com ele.

## Ver quem traduziu um texto e quem o verificou {#see-who-translated-a-text-and-who-checked-it}

A coluna **Estado** mostra até onde chegou cada texto e, portanto, o que há a fazer:

| Estado | O que fazer |
|---|---|
| **Por traduzir** | Escreva a tradução. |
| **Por confirmar** | Compare a tradução com o original e corrija-a, por exemplo porque o texto original mudou. |
| **A rever** | Leia a tradução e corrija-a se necessário. |
| **Revisto em parte** | O mesmo. O texto veio num pull request do qual uma pessoa verificou apenas uma parte. |
| **Revisto** | Nada. Se alterar a tradução, tem de ser revista novamente. |

Depois de cada um dos quatro primeiros, prima Ctrl+Enter. Clique no cabeçalho **Estado** para ordenar a lista, com os textos que precisam de trabalho primeiro.

Deixe o rato sobre um estado para ver estes passos como um pequeno diagrama. Assinala o passo atual e indica quem traduziu e quem reviu o texto, na medida em que isso é conhecido, e o que fazer a seguir.

**Mostrar todas as colunas** na barra de ferramentas mostra o que o ficheiro de tradução regista, em colunas separadas. Duas delas dizem-lhe até que ponto pode confiar numa tradução:

| Coluna | O que indica |
|---|---|
| **Origem** | Quem fez a tradução: o nome de uma pessoa ou o nome de uma ferramenta de IA. **Desconhecida** significa que nada mostra quem a fez. Uma ferramenta de IA cujo modelo não seja conhecido é indicada como tal. |
| **Revisão** | Se uma pessoa a verificou: **Não revisto**, **Revisto em parte** ou **Revisto**, com o nome do revisor. |

Uma tradução por IA é sempre indicada como tal. Normalmente permanece **A rever** até uma pessoa a ter lido e marcado.

A exceção: alguns textos estão **Revisto** sem o nome de um revisor. São iguais à tradução da Microsoft da mesma opção, comando ou propriedade, e a nota do texto selecionado tem a ligação para ela.

Quando o texto original muda, a respetiva tradução tem de ser verificada novamente.

## Trabalhar com os ficheiros de tradução {#work-with-the-translation-files}

Os tradutores trabalham num ficheiro por cada língua, como `xliff/fr.xlf` na pasta do projeto. Tem os textos de todos os ficheiros do programa e também o que esses ficheiros não podem conter: a origem, a revisão e as notas. O programa não o lê. Lê os seus próprios ficheiros `.resx` e `string-resources.json`, que são escritos a partir do ficheiro de tradução.

No próprio projeto do OpenDevelop, a compilação escreve-os, e apenas os ficheiros de tradução estão no repositório. Se adicionar um texto em inglês ao OpenDevelop, clique com o botão direito no projeto no painel **Projetos**, escolha **Atualizar ficheiros de tradução** e faça commit dos ficheiros `.xlf` alterados juntamente com ele.

Os ficheiros de tradução são XLIFF 2.1, um formato padrão, pelo que uma ferramenta de tradução que leia XLIFF 2.1 também os pode editar. A origem de um texto alterado dessa forma é **Desconhecida**, e conta como **Não revisto** até alguém o marcar no Tradutor.

## Utilizar os mesmos termos {#use-the-same-terms}

Os termos estão à direita. Cada um tem uma tradução preferida e pode ter outras permitidas, formas da palavra e traduções que não devem ser utilizadas.

- Selecione um texto para ver os termos nele.
- Selecione um termo e escolha o botão de filtro para ver todos os textos que o utilizam. A lista indica também quantos deles não seguem o termo.
- Altere a tradução preferida de um termo, e o Tradutor apresenta os textos que têm a antiga, com o novo texto ao lado. Desassinale os que quer deixar como estão e escolha **Substituir selecionados**.
- Para uma língua com terminações, como o russo ou o finlandês, introduza como forma da palavra a parte que nunca muda.

Os termos estão num ficheiro TBX, um formato padrão que outras ferramentas de tradução também leem. O botão de importação recupera os termos de outro ficheiro TBX que os seus textos utilizem.

## Criar um projeto para a sua própria aplicação {#make-a-project-for-your-own-app}

Escolha **Ficheiro > Novo > Solução** e selecione **Translation Project**. O ficheiro `.transproj` indica os ficheiros a traduzir:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Indica os ficheiros com os textos originais. As traduções, como `Text.fr.resx` para `Text.resx`, são encontradas pelos nomes, e um ficheiro que falte é criado com a primeira tradução. `<Languages>` apresenta as línguas, como `de;fr`. Quando está vazio, o projeto tem as línguas que os respetivos ficheiros têm.

`<XliffFolder>` indica a pasta dos ficheiros de tradução. Um projeto novo tem-no. Acrescente esta linha a um `<PropertyGroup>` de um mais antigo:

```xml
<XliffFolder>xliff</XliffFolder>
```

Sem ele, o projeto não tem ficheiros de tradução, e o Tradutor não mostra quem traduziu nem quem verificou um texto.

### Manter os dois tipos de ficheiros iguais {#keep-both-kinds-of-files-the-same}

Num projeto criado a partir do modelo, coloque no repositório os ficheiros de tradução e os ficheiros do programa. Guardar uma língua no Tradutor escreve ambos. Para o fazer à mão, clique com o botão direito no projeto no painel **Projetos**:

- **Atualizar ficheiros de tradução** recupera textos que foram adicionados, alterados ou removidos nos ficheiros do programa, por exemplo depois de obter novos commits.
- **Escrever ficheiros do programa** escreve os ficheiros do programa a partir dos ficheiros de tradução, por exemplo depois de editar um ficheiro `.xlf` com outra ferramenta.

Se uma tradução foi alterada nos dois sítios, o texto do ficheiro do programa é mantido e tem de ser verificado novamente. O outro fica na nota do texto.

### Manter apenas os ficheiros de tradução {#keep-only-the-translation-files}

Com o pacote [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), a compilação cria os ficheiros `.resx` das outras línguas, como no próprio projeto do OpenDevelop. Só os ficheiros `.xlf` estão então no repositório. O pacote é uma versão de pré-visualização. O modelo **Translation Project** não o utiliza, pelo que tem de alterar o projeto à mão:

1. Se o seu programa já tiver traduções, escolha primeiro **Atualizar ficheiros de tradução**, para que os ficheiros `.xlf` tenham todas. Faça commit dos ficheiros `.xlf` e depois elimine os ficheiros antigos das outras línguas, como `Texts.fr.resx`. Se permanecerem, a compilação do programa para com o erro MSB3577, porque cada língua está lá duas vezes.
2. Indique o SDK e a respetiva versão na primeira linha do ficheiro `.transproj` e apresente as línguas. Este exemplo está numa pasta `translations` junto à pasta `App` do programa:

   ```xml
   <Project Sdk="LeXtudio.Translation.Sdk/0.1.0-preview.12.1">
     <PropertyGroup>
       <Languages>de;fr</Languages>
       <TranslationRoot>..</TranslationRoot>
     </PropertyGroup>
     <ItemGroup>
       <TranslationSource Include="../App/Resources/*.resx" />
     </ItemGroup>
   </Project>
   ```

   `<TranslationRoot>` é uma pasta que tem abaixo dela todos os ficheiros com textos originais.
3. Acrescente este target ao ficheiro de projeto do programa. A pasta em `Link` é a que tem o ficheiro `.resx` original:

   ```xml
   <Target Name="AddTranslations" BeforeTargets="AssignTargetPaths">
     <MSBuild Projects="../translations/App.transproj" RemoveProperties="TargetFramework;RuntimeIdentifier;OutputPath">
       <Output TaskParameter="TargetOutputs" ItemName="Translation" />
     </MSBuild>
     <ItemGroup>
       <EmbeddedResource Include="@(Translation)" Link="Resources\%(Filename)%(Extension)" />
     </ItemGroup>
   </Target>
   ```

4. Compile o programa e verifique que mostra as traduções. A compilação escreve os ficheiros das outras línguas abaixo de `obj/culture` na pasta do projeto de tradução.

O OpenDevelop tem o SDK incluído. O `dotnet build` obtém-no do nuget.org e precisa do .NET 10 ou posterior.

### Utilizar os termos de outro projeto {#use-the-terms-of-another-project}

Uma extensão deve utilizar as mesmas palavras que o programa que estende. Com o SDK, o seu projeto de tradução pode fazer referência ao do programa:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Os termos do outro projeto também contam aqui. Só podem ser alterados lá.
- Um termo pertence a um único projeto. Se uma palavra estiver em ambas as listas, a compilação para com o erro LXTR005, que a indica. Remova-a da sua própria lista.
- Sem `<Languages>`, o projeto tem as línguas do outro.
- Os textos do outro projeto ficam lá. Não são compilados nem contados aqui.

Isto precisa da versão 0.1.0-preview.12.1 do SDK ou posterior.
