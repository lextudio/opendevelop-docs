# A solução e seus projetos

`Extensibility.Workspaces()` lê a solução aberta, a altera, a compila e inicia os projetos dela. Todos os caminhos são caminhos completos.

## Ler {#read}

`GetSolutionAsync` retorna uma cópia da solução. Ela não muda quando a solução muda.

```csharp
var solution = await Extensibility.Workspaces().GetSolutionAsync(cancellationToken);
foreach (var project in solution?.Projects ?? [])
	foreach (var package in project.PackageReferences)
		Console.WriteLine($"{project.Name}: {package.Name} {package.Version}");
```

Um projeto tem os arquivos, pastas, referências, pacotes, perfis de inicialização e grupos de saída dele. A configuração e a plataforma dele são as ativas. Leia qualquer propriedade MSBuild, avaliada para a configuração ativa, com `GetProjectPropertiesAsync`.

Um arquivo tem os metadados de item, como `CopyToOutputDirectory`, e informa de qual projeto compartilhado ele vem. O `SolutionConfigurations` da solução informa qual configuração de cada projeto cada um compila.

`ExternalFiles` lista os arquivos fora da pasta do projeto, como arquivos vinculados. Uma referência de assembly tem `ResolvedPath` quando o arquivo é encontrado a partir do hint path ou ao lado do projeto; um assembly de framework, que só a compilação encontra, não tem. A solução e as pastas dela têm o `Guid`, e as `Properties` da solução guardam as entradas das seções `SolutionProperties` e `ExtensibilityGlobals`. Uma referência de assembly informa o `Type` (um assembly, uma biblioteca de tipos COM ou um manifesto nativo), e um grupo de saída fornece os `Details` de cada arquivo: se é a saída principal e o caminho dele abaixo da pasta de saída.

`PropertyPages` descreve as propriedades que uma página de configurações mostraria: cada página tem categorias e propriedades, e cada propriedade tem o tipo, os valores que uma enumeração permite, se vale para todas as configurações e se é mantida no arquivo de projeto ou no arquivo `.user`. Os próprios valores vêm de `GetProjectConfigurationAsync`:

```csharp
var projects = await Extensibility.Workspaces().QueryProjectsAsync(
	query => query.Where(p => p.Path == projectPath).Select(p => p.PropertyPages), cancellationToken);
foreach (var page in projects.Single())
	foreach (var property in page.Properties.Where(p => p.IsVisible))
		Console.WriteLine($"{page.DisplayName} / {property.DisplayName}: {property.Type}");
```

As páginas são as do próprio OpenDevelop (Application, Build, Build events, Signing, Debug, Reference paths) e as que o SDK do projeto declara, como as do SDK do Razor.

`GetProjectConfigurationAsync` avalia um projeto em outra configuração, plataforma ou estrutura de destino. Passe `null` para a ativa:

```csharp
var release = await Extensibility.Workspaces().GetProjectConfigurationAsync(
	project.Path, "Release", platform: null, targetFramework: null, ["Optimize"], cancellationToken);
var assembly = release.OutputGroups.FirstOrDefault(g => g.Name == "Built")?.Outputs[0];
```

`release.PropertyDetails` também informa como cada propriedade está escrita e qual arquivo a define: o arquivo de projeto, o arquivo `.user` dele ou um importado.

`QueryProjectsAsync` executa uma consulta LINQ sobre os projetos. `TrackProjectsAsync` a executa novamente quando projetos, arquivos, referências ou propriedades mudam, e avisa quando o resultado é diferente.

## Alterar {#change}

`UpdateAsync` recebe um lote de alterações. Todas são verificadas antes que a primeira seja feita.

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.CreateFile(project.Path, "/work/App/Greeter.cs", "class Greeter { }")
	.SetPackageReference(project.Path, "Newtonsoft.Json", "13.0.4")
	.SetProperty(project.Path, "Nullable", "enable"), cancellationToken);
```

Um lote também pode:

- renomear e remover arquivos, pastas e projetos;
- adicionar arquivos de fora do projeto como links e definir metadados de item;
- adicionar e remover referências a projetos, projetos compartilhados, assemblies, bibliotecas de tipos COM e manifestos nativos, e informar se são copiados para a saída;
- adicionar projetos, pastas de solução e configurações de solução;
- adicionar e remover as configurações e plataformas de um projeto;
- escolher os projetos de inicialização;
- adicionar, renomear, copiar, alterar e remover perfis de inicialização.

`SetProperty` vale para todas as configurações. `SetConfigurationProperty` altera uma configuração ou plataforma e deixa as outras como estão. O valor é texto simples, a menos que você passe `isExpression: true`, o que permite que o MSBuild expanda `$(...)`:

```csharp
await Extensibility.Workspaces().UpdateAsync(batch => batch
	.SetConfigurationProperty(project.Path, "DefineConstants", "$(DefineConstants);TRACING", "Release", platform: null, isExpression: true)
	.SetFileMetadata(project.Path, "/work/App/settings.json", "CopyToOutputDirectory", "PreserveNewest"), cancellationToken);
```

Cada alteração é verificada em relação à solução como ela estava antes do lote. Use um segundo lote para alterar o que o primeiro adiciona.

Os pacotes são restaurados depois do lote quando uma referência de pacote ou de projeto muda.

## Compilar e executar {#build-and-run}

```csharp
var result = await Extensibility.Workspaces().BuildAsync([project.Path], cancellationToken);
if (result.Succeeded)
	await Extensibility.Workspaces().RunAsync(project.Path, cancellationToken);
```

Passe `null` para a solução inteira ou para os projetos de inicialização dela. `DebugAsync` inicia com o depurador. `RebuildAsync` e `CleanAsync` funcionam como `BuildAsync`.

Esses métodos lançam `InvalidOperationException` quando uma compilação ou uma sessão de depuração está em execução, e `UnauthorizedAccessException` quando o usuário não confia na pasta.
