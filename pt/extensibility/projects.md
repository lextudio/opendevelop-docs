# A solução e os respetivos projetos

`Extensibility.Workspaces()` lê a solução aberta, altera-a, compila-a e arranca os respetivos projetos. Todos os caminhos são caminhos completos.

## Ler {#read}

`GetSolutionAsync` devolve uma cópia da solução. Não muda quando a solução muda.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Um projeto tem os seus ficheiros, pastas, referências, pacotes, perfis de arranque e grupos de saída. A sua configuração e plataforma são as ativas. Leia qualquer propriedade do MSBuild, avaliada para a configuração ativa, com `GetProjectPropertiesAsync`.

Um ficheiro tem os seus metadados de item, como `CopyToOutputDirectory`, e indica de que projeto partilhado provém. As `SolutionConfigurations` da solução indicam que configuração de cada projeto compilam.

`ExternalFiles` apresenta os ficheiros fora da pasta do projeto, como os ficheiros ligados. Uma referência a uma assemblagem tem `ResolvedPath` quando o ficheiro é encontrado a partir do caminho de sugestão ou junto ao projeto; uma assemblagem da framework, que só a compilação encontra, não o tem. A solução e as respetivas pastas têm o seu `Guid`, e as `Properties` da solução contêm as entradas das secções `SolutionProperties` e `ExtensibilityGlobals`. Uma referência a uma assemblagem indica o seu `Type` (uma assemblagem, uma biblioteca de tipos COM ou um manifesto nativo), e um grupo de saída fornece os `Details` de cada ficheiro: se é a saída principal e o seu caminho por baixo da pasta de saída.

`PropertyPages` descreve as propriedades que uma página de definições mostraria: cada página tem categorias e propriedades, e cada propriedade tem o seu tipo, os valores que uma enumeração permite, se se aplica a todas as configurações e se é guardada no ficheiro de projeto ou no ficheiro `.user`. Os próprios valores vêm de `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

As páginas são as do próprio OpenDevelop (Aplicação, Compilar, Eventos de compilação, Assinatura, Depurar, Caminhos de referência) e as que o SDK do projeto declara, como as do SDK Razor.

`GetProjectConfigurationAsync` avalia um projeto noutra configuração, plataforma ou framework de destino. Passe `null` para a ativa:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` também indica como está escrita cada propriedade e que ficheiro a define: o ficheiro de projeto, o respetivo ficheiro `.user` ou um importado.

`QueryProjectsAsync` executa uma consulta LINQ sobre os projetos. `TrackProjectsAsync` executa-a novamente quando os projetos, ficheiros, referências ou propriedades mudam e informa-o quando o resultado é diferente.

## Alterar {#change}

`UpdateAsync` recebe um lote de alterações. São todas verificadas antes de a primeira ser feita.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Um lote também pode:

- mudar o nome e remover ficheiros, pastas e projetos;
- adicionar ficheiros de fora do projeto como ligações e definir metadados de item;
- adicionar e remover referências a projetos, projetos partilhados, assemblagens, bibliotecas de tipos COM e manifestos nativos, e indicar se são copiadas para a saída;
- adicionar projetos, pastas de solução e configurações de solução;
- adicionar e remover as configurações e plataformas de um projeto;
- escolher os projetos de arranque;
- adicionar, mudar o nome, copiar, alterar e remover perfis de arranque.

`SetProperty` aplica-se a todas as configurações. `SetConfigurationProperty` altera uma configuração ou plataforma e deixa as outras como estão. O valor é texto simples, a menos que passe `isExpression: true`, o que permite ao MSBuild expandir `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Cada alteração é verificada contra a solução tal como estava antes do lote. Utilize um segundo lote para alterar o que o primeiro adiciona.

Os pacotes são restaurados após o lote quando uma referência a um pacote ou a um projeto mudou.

## Compilar e executar {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Passe `null` para a solução inteira ou para os respetivos projetos de arranque. `DebugAsync` arranca com o depurador. `RebuildAsync` e `CleanAsync` funcionam como `BuildAsync`.

Estes métodos lançam `InvalidOperationException` quando há uma compilação ou uma sessão de depuração em curso, e `UnauthorizedAccessException` quando o utilizador não confia na pasta.
