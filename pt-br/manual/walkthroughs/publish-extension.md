<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Publicar um suplemento

Empacote seu suplemento, teste o pacote e deixe outras pessoas o instalarem pelo GitHub.

Este é o guia passo a passo **Publicar um suplemento** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Abrir seu suplemento {#open}

Abra a solução de um suplemento que funcione. O guia "Escreva um suplemento simples" mostra como escrever um.

## 2. Empacotar o suplemento {#pack}

Clique com o botão direito no projeto, escolha "Abrir no Terminal" e digite este comando:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

A pasta bin/odaddin agora tem um arquivo com o nome do projeto que termina em .odaddin.

Depois marque esta etapa como concluída.

## 3. Testar o pacote {#test}

Abra "Ferramentas > Gerenciador de Suplementos", escolha "Instalar do arquivo" e selecione o arquivo. Reinicie o OpenDevelop e teste o suplemento como seus usuários vão usá-lo.

Depois marque esta etapa como concluída.

## 4. Publicar no GitHub {#release}

Coloque o código em um repositório público do GitHub. Crie ali uma release com a tag v1.0.0 e anexe o arquivo, pelo site ou com a GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

A tag precisa corresponder à versão do pacote.

Depois marque esta etapa como concluída.

## 5. Explicar aos outros como instalar {#users}

Os usuários informam seu repositório no formato owner/name em "Ferramentas > Opções > Suplementos > Repositórios confiáveis". O Gerenciador de Suplementos passa então a oferecer seu suplemento e as atualizações dele. Um suplemento tem todos os direitos do usuário, por isso diga quem você é.

Depois marque esta etapa como concluída.

## 6. Continuar aprendendo {#more}

O guia lista as regras para as versões e as outras formas de publicar.

[Abrir o guia](../../../extensibility/publishing.md)

## Saiba mais {#read-more}

- [AddIns](../../../manual/addins.md)
