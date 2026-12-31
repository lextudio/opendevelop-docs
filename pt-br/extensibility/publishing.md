# Empacotar e publicar

As extensões são publicadas como arquivos `.odaddin` no GitHub Releases. Não há registro nem aprovação centralizada.

As extensões precisam do OpenDevelop 6.0.0 ou mais recente, então diga isso no README e nas notas de versão.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir as etapas no IDE, use um guia passo a passo: [Publicar um suplemento](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Criar o pacote {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

O resultado é `bin/odaddin/<project name>.odaddin`. A versão é gravada no manifesto para você. Ela precisa ser uma [Versão Semântica](https://semver.org/), como `1.2.3` ou `1.2.3-rc.1`.

Para testar o pacote, escolha **Instalar do arquivo...** no Gerenciador de Suplementos.

## Publicar {#publish-it}

Crie um lançamento em um repositório **público** do GitHub. A tag dele é `v` seguida da versão do pacote:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- A tag e a versão no pacote precisam coincidir. Caso contrário, o OpenDevelop não o instala.
- Mantenha o nome do arquivo igual em todos os lançamentos. O OpenDevelop o usa para reconhecer a extensão.
- Um lançamento pode conter várias extensões. Elas compartilham então a versão dele.
- Marque as versões de teste como pré-lançamentos. Uma versão final do OpenDevelop só as mostra quando **Mostrar pré-lançamentos** está marcado no Gerenciador de Suplementos.

## Como os usuários instalam {#how-users-install-it}

Os usuários adicionam o seu repositório, como `owner/repo`, em **Ferramentas > Opções > Suplementos > Repositórios confiáveis**. Depois disso, o Gerenciador de Suplementos oferece as suas extensões e as atualizações delas. Diga aos usuários por que eles podem confiar em você, porque uma extensão é executada com todos os direitos deles, mesmo em um processo próprio.

## Outras formas de publicar {#other-ways-to-publish}

Extensões úteis sob a Licença MIT podem ser propostas para o [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), que é confiável por padrão. Proponha uma com uma issue "New add-in proposal" em [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). A aprovação não é garantida. O [guia de contribuição do OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compara as opções.
