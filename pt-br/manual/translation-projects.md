# Traduzir muitos arquivos juntos

Um projeto de tradução reúne todos os arquivos com textos em uma única área de trabalho. Você vê todos os textos de um idioma em uma só lista, com o arquivo em que estão, e os mesmos termos são usados em todo lugar. O próprio OpenDevelop é traduzido com um. Para editar um único arquivo, consulte [Traduzir arquivos .resx](translator.md).

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Traduzir um programa](walkthroughs/translate-a-program.md).
<!-- /walkthroughs -->

## Traduzir o OpenDevelop {#translate-opendevelop}

1. Obtenha o código-fonte: clone `https://github.com/lextudio/OpenDevelop`.
2. Escolha **Arquivo > Abrir > Projeto/Solução** e abra `translations/OpenDevelop.transproj` nele. Você não precisa compilar o OpenDevelop.
3. Uma guia lista os idiomas e os arquivos, e o quanto cada um está avançado. Se ela não abrir sozinha, clique com o botão direito no projeto no painel **Projetos** e escolha **Traduzir**.
4. Escolha **Abrir** ao lado do seu idioma.
5. Verifique o seu nome acima da lista, na caixa com a imagem de uma pessoa. Ele vem da sua conta do GitHub quando você está conectado, ou então das suas configurações do Git, e você pode digitar outro. Ele é gravado nos arquivos de tradução junto com o que você traduz ou revisa, portanto todos podem lê-lo.
6. Selecione um texto e leia o original e a tradução nas duas caixas grandes abaixo da lista. Corrija a tradução se estiver errada. Depois pressione Ctrl+Enter, ou escolha **Revisado, próximo**: isso marca o texto como revisado e vai para o seguinte. Para deixar um texto para outra pessoa, pressione Ctrl+Shift+Enter ou escolha **Ignorar**.
7. Salve com **Arquivo > Salvar tudo**. Isso grava o arquivo de tradução do seu idioma, como `translations/xliff/fr.xlf`.
8. Faça commit desse arquivo com o Git, e de `translations/OpenDevelop.tbx` se você alterou termos, e abra um pull request.

Os arquivos que o OpenDevelop lê são gerados a partir dos arquivos de tradução quando ele é compilado, portanto não há mais nada a alterar. Os textos em inglês estão em `StringResources.resx` e nos arquivos `string-resources.json` dos suplementos.

Você não precisa terminar um idioma. Um pull request com alguns textos revisados também ajuda. Quando você abre o projeto novamente, o Tradutor mostra o idioma, os filtros e o texto onde você parou.

### Se você não usa o Git {#if-you-do-not-use-git}

*Ainda não testado: abrir o projeto a partir de um arquivo ZIP extraído no IDE. Compilá-lo dessa forma funcionou.*

Git e um pull request são a forma que recomendamos: vemos exatamente o que você alterou, e o seu nome fica no histórico. Se você não usa o Git, pode enviar o arquivo:

1. No lugar do passo 1, baixe o [código-fonte como um arquivo ZIP](https://github.com/lextudio/OpenDevelop/archive/refs/heads/master.zip) e extraia-o.
2. Faça os passos 2 a 7.
3. Coloque o arquivo de tradução do seu idioma em um arquivo ZIP. O GitHub não aceita arquivos `.xlf` como estão.
4. Anexe o arquivo ZIP a um comentário na [issue do seu idioma](https://github.com/lextudio/OpenDevelop/issues?q=is%3Aissue+label%3Afeature%3Alocalization+%22Translation+feedback%22) e diga em que dia você baixou o código-fonte. Nós adicionamos as suas alterações por você.

Envie o arquivo logo depois de baixar o código-fonte. Quanto mais você esperar, mais textos terão mudado nesse meio-tempo.

## Encontrar no que trabalhar {#find-what-to-work-on}

- **Comece aqui** mostra apenas os textos que os usuários mais veem, como o menu principal e a Página Inicial. É uma boa primeira rodada.
- **Ocultar as revisadas** deixa de fora o que já está pronto. Funciona junto com os outros filtros.
- A primeira caixa mostra apenas alguns dos textos, como os que não têm tradução ou que têm um problema.
- **Não revisado** na primeira caixa mostra as traduções que ninguém verificou ainda.
- A segunda caixa mostra apenas os textos de um arquivo.
- **Reference language** mostra outro idioma ao lado do original.

## Verificar se uma tradução se encaixa {#see-whether-a-translation-fits}

Um texto curto muitas vezes pode ser traduzido de várias maneiras. Abaixo da lista você vê o que ajuda a decidir:

- **Where it appears** nomeia os lugares do texto no programa, até três.
- Um texto de um menu é mostrado no menu dele, com as traduções dos itens ao redor. Uma tecla de acesso que o menu tem mais de uma vez é marcada. Clique em um item para ir ao texto dele.
- Um diagrama mostra textos relacionados: os que têm o mesmo original ou um parecido, o mesmo termo, ou são da mesma área. Aponte para um cartão para ver como ele se relaciona e clique nele para ir até lá. A seta na barra de ferramentas volta. O botão **Mostrar como diagrama** alterna entre o diagrama e uma lista.

Uma parte que não tem nada a mostrar para um texto fica oculta. O botão **Detalhes da entrada selecionada** na barra de ferramentas oculta tudo e mostra novamente.

Alguns textos têm uma tecla de acesso, como `&Open`, ou um marcador de posição, como `{0}`. Deixe o mouse sobre a caixa do original ou da tradução para ler o que fazer com ele.

## Ver quem traduziu um texto e quem o verificou {#see-who-translated-a-text-and-who-checked-it}

A coluna **Estado** mostra o quanto cada texto avançou e, portanto, o que há a fazer:

| Estado | O que fazer |
|---|---|
| **Não traduzido** | Escreva a tradução. |
| **A confirmar** | Compare a tradução com o original e corrija-a, por exemplo porque o texto original mudou. |
| **A revisar** | Leia a tradução e corrija-a se necessário. |
| **Revisado em parte** | O mesmo. O texto veio em um pull request do qual uma pessoa verificou apenas uma parte. |
| **Revisado** | Nada. Se você alterar a tradução, ela precisa ser revisada novamente. |

Depois de cada um dos quatro primeiros, pressione Ctrl+Enter. Clique no cabeçalho **Estado** para ordenar a lista, com os textos que precisam de trabalho primeiro.

Deixe o mouse sobre um estado para ver esses passos como um pequeno diagrama. Ele marca o passo atual e nomeia quem traduziu e quem revisou o texto, até onde isso é conhecido, e o que fazer a seguir.

**Mostrar todas as colunas** na barra de ferramentas mostra o que o arquivo de tradução registra, em colunas separadas. Duas delas dizem até que ponto você pode confiar em uma tradução:

| Coluna | O que ela diz |
|---|---|
| **Origem** | Quem fez a tradução: o nome de uma pessoa ou o nome de uma ferramenta de IA. **Desconhecida** significa que nada mostra quem a fez. Uma ferramenta de IA cujo modelo não é conhecido é nomeada como tal. |
| **Revisão** | Se uma pessoa a verificou: **Não revisado**, **Revisado em parte** ou **Revisado**, com o nome do revisor. |

Uma tradução feita por IA é sempre nomeada como tal. Normalmente ela permanece **A revisar** até que uma pessoa a tenha lido e marcado.

A exceção: alguns textos estão como **Revisado** sem o nome de um revisor. Eles são iguais à tradução da Microsoft para a mesma opção, comando ou propriedade, e a nota do texto selecionado tem o link para ela.

Quando o texto original muda, a tradução dele precisa ser verificada novamente.

## Trabalhar com os arquivos de tradução {#work-with-the-translation-files}

Os tradutores trabalham em um arquivo para cada idioma, como `xliff/fr.xlf` na pasta do projeto. Ele tem os textos de todos os arquivos do programa e também o que esses arquivos não podem conter: a origem, a revisão e notas. O programa não o lê. Ele lê os próprios arquivos `.resx` e `string-resources.json`, que são gravados a partir do arquivo de tradução.

No projeto do próprio OpenDevelop, a compilação os grava, e apenas os arquivos de tradução estão no repositório. Se você adicionar um texto em inglês ao OpenDevelop, clique com o botão direito no projeto no painel **Projetos**, escolha **Atualizar arquivos de tradução** e faça commit dos arquivos `.xlf` alterados junto com ele.

Os arquivos de tradução são XLIFF 2.1, um formato padrão, portanto uma ferramenta de tradução que lê XLIFF 2.1 também pode editá-los. A origem de um texto alterado dessa forma é **Desconhecida**, e ele conta como **Não revisado** até que alguém o marque no Tradutor.

## Usar os mesmos termos {#use-the-same-terms}

Os termos ficam à direita. Cada um tem uma tradução preferida e pode ter outras permitidas, formas da palavra e traduções que não devem ser usadas.

- Selecione um texto para ver os termos nele.
- Selecione um termo e escolha o botão de filtro para ver todos os textos que o usam. A lista também diz quantos deles não seguem o termo.
- Altere a tradução preferida de um termo, e o Tradutor lista os textos que têm a antiga, com o novo texto ao lado. Desmarque a caixa dos que deseja deixar como estão e escolha **Substituir selecionados**.
- Para um idioma com desinências, como o russo ou o finlandês, informe como forma da palavra a parte dela que nunca muda.

Os termos ficam em um arquivo TBX, um formato padrão que outras ferramentas de tradução também leem. O botão de importação incorpora os termos de outro arquivo TBX que os seus textos usam.

## Criar um projeto para o seu próprio aplicativo {#make-a-project-for-your-own-app}

Escolha **Arquivo > Novo > Solução** e selecione **Translation Project**. O arquivo `.transproj` nomeia os arquivos a traduzir:

```xml
<ItemGroup>
  <TranslationSource Include="**/*.resx" Exclude="**/bin/**;**/obj/**" />
</ItemGroup>
```

Ele nomeia os arquivos com os textos originais. As traduções, como `Text.fr.resx` para `Text.resx`, são encontradas pelos nomes, e um arquivo que falta é criado com a primeira tradução dele. `<Languages>` lista os idiomas, como `de;fr`. Quando está vazio, o projeto tem os idiomas que os arquivos dele têm.

`<XliffFolder>` nomeia a pasta dos arquivos de tradução. Um projeto novo a tem. Adicione esta linha a um `<PropertyGroup>` de um mais antigo:

```xml
<XliffFolder>xliff</XliffFolder>
```

Sem ela, o projeto não tem arquivos de tradução, e o Tradutor não mostra quem traduziu e quem verificou um texto.

### Manter os dois tipos de arquivos iguais {#keep-both-kinds-of-files-the-same}

Em um projeto do modelo, coloque no repositório os arquivos de tradução e os arquivos do programa. Salvar um idioma no Tradutor grava os dois. Para fazer isso à mão, clique com o botão direito no projeto no painel **Projetos**:

- **Atualizar arquivos de tradução** incorpora os textos que foram adicionados, alterados ou removidos nos arquivos do programa, por exemplo depois que você baixou novos commits.
- **Gravar arquivos do programa** grava os arquivos do programa a partir dos arquivos de tradução, por exemplo depois que você editou um arquivo `.xlf` com outra ferramenta.

Se uma tradução foi alterada nos dois lugares, o texto do arquivo do programa é mantido e precisa ser verificado novamente. O outro fica na nota do texto.

### Manter apenas os arquivos de tradução {#keep-only-the-translation-files}

Com o pacote [LeXtudio.Translation.Sdk](https://www.nuget.org/packages/LeXtudio.Translation.Sdk), a compilação cria os arquivos `.resx` dos outros idiomas, como no projeto do próprio OpenDevelop. Então apenas os arquivos `.xlf` ficam no repositório. O pacote é uma versão prévia. O modelo **Translation Project** não o usa, portanto altere o projeto à mão:

1. Se o seu programa já tem traduções, escolha primeiro **Atualizar arquivos de tradução**, para que os arquivos `.xlf` tenham todas elas. Faça commit dos arquivos `.xlf` e depois exclua os arquivos antigos dos outros idiomas, como `Texts.fr.resx`. Se eles permanecerem, a compilação do programa para com o erro MSB3577, porque cada idioma fica duplicado.
2. Nomeie o SDK e a versão dele na primeira linha do arquivo `.transproj` e liste os idiomas. Este exemplo fica em uma pasta `translations` ao lado da pasta `App` do programa:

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

   `<TranslationRoot>` é uma pasta que tem abaixo dela todos os arquivos com os textos originais.
3. Adicione este destino ao arquivo de projeto do programa. A pasta em `Link` é a que tem o arquivo `.resx` original:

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

4. Compile o programa e verifique se ele mostra as traduções. A compilação grava os arquivos dos outros idiomas abaixo de `obj/culture`, na pasta do projeto de tradução.

O OpenDevelop tem o SDK incluído. O `dotnet build` o obtém do nuget.org e precisa do .NET 10 ou posterior.

### Usar os termos de outro projeto {#use-the-terms-of-another-project}

Uma extensão deve usar as mesmas palavras que o programa que ela estende. Com o SDK, o projeto de tradução dela pode referenciar o do programa:

```xml
<ItemGroup>
  <ProjectReference Include="../../App/translations/App.transproj" />
</ItemGroup>
```

- Os termos do outro projeto também contam aqui. Eles só podem ser alterados lá.
- Um termo pertence a um único projeto. Se uma palavra estiver nas duas listas, a compilação para com o erro LXTR005, que a nomeia. Remova-a da sua própria lista.
- Sem `<Languages>`, o projeto tem os idiomas do outro.
- Os textos do outro projeto permanecem lá. Eles não são compilados nem contados aqui.

Isto precisa da versão 0.1.0-preview.12.1 do SDK ou de uma posterior.
