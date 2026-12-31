# Empacotar e publicar

As extensões são publicadas como ficheiros `.odaddin` nas GitHub Releases. Não há registo nem aprovação central.

As extensões precisam do OpenDevelop 6.0.0 ou posterior, por isso indique-o no README e nas notas de lançamento.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Para seguir os passos no IDE, utilize um guia passo a passo: [Publicar um suplemento](../manual/walkthroughs/publish-extension.md).
<!-- /walkthroughs -->

## Criar o pacote {#create-the-package}

```bash
dotnet build -c Release -t:PackOdAddin \
  -p:OpenDevelopDistributionBuild=true \
  -p:OpenDevelopAddinReleaseVersion=1.2.3
```

O resultado é `bin/odaddin/<project name>.odaddin`. A versão é escrita no manifesto por si. Tem de ser uma [versão semântica](https://semver.org/) como `1.2.3` ou `1.2.3-rc.1`.

Para testar o pacote, escolha **Instalar a partir de arquivo** no Gestor de suplementos.

## Publicar {#publish-it}

Crie uma release num repositório GitHub **público**. A respetiva etiqueta é `v` seguido da versão do pacote:

```bash
gh release create v1.2.3 bin/odaddin/MyExtension.odaddin
```

- A etiqueta e a versão no pacote têm de coincidir. Caso contrário, o OpenDevelop não o instala.
- Mantenha o mesmo nome de ficheiro em todas as releases. O OpenDevelop utiliza-o para reconhecer a extensão.
- Uma release pode conter várias extensões. Nesse caso, partilham a mesma versão.
- Marque as versões de teste como pré-lançamentos. Uma versão final do OpenDevelop só as mostra quando **Mostrar versões preliminares** está assinalado no Gestor de suplementos.

## Como os utilizadores a instalam {#how-users-install-it}

Os utilizadores adicionam o seu repositório, como `owner/repo`, em **Ferramentas > Opções > Suplementos > Repositórios de confiança**. Depois disso, o Gestor de suplementos oferece as suas extensões e respetivas atualizações. Explique aos utilizadores porque podem confiar em si, porque uma extensão é executada com todos os direitos deles, mesmo num processo próprio.

## Outras formas de publicar {#other-ways-to-publish}

As extensões úteis sob a licença MIT podem ser propostas para o [opendevelop-addins](https://github.com/lextudio/opendevelop-addins), que é de confiança por predefinição. Proponha uma com uma issue "New add-in proposal" em [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose). A aprovação não é garantida. O [guia de contribuição do OpenDevelop](https://github.com/lextudio/OpenDevelop/blob/master/CONTRIBUTING.md) compara as opções.
