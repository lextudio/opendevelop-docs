<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Publicar um suplemento

Empacote o seu suplemento, teste o pacote e permita que outras pessoas o instalem a partir do GitHub.

Este é o guia passo a passo **Publicar um suplemento** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Abrir o seu suplemento {#open}

Abra a solução de um suplemento que funcione. O guia "Escrever um suplemento simples" mostra como escrever um.

## 2. Empacotar o suplemento {#pack}

Clique com o botão direito no projeto, escolha "Abrir no Terminal" e introduza este comando:

```bash
dotnet build -c Release -t:PackOdAddin -p:OpenDevelopDistributionBuild=true -p:OpenDevelopAddinReleaseVersion=1.0.0
```

A pasta bin/odaddin tem agora um ficheiro com o nome do projeto que termina em .odaddin.

Depois marque este passo como concluído.

## 3. Testar o pacote {#test}

Abra "Ferramentas > Gestor de suplementos", escolha "Instalar a partir de arquivo" e selecione o ficheiro. Reinicie o OpenDevelop e experimente o suplemento tal como os seus utilizadores o farão.

Depois marque este passo como concluído.

## 4. Publicar no GitHub {#release}

Ponha o código num repositório público do GitHub. Crie aí uma release com a tag v1.0.0 e anexe o ficheiro, no site ou com a GitHub CLI:

```bash
gh release create v1.0.0 bin/odaddin/MyExtension.odaddin
```

A tag tem de corresponder à versão do pacote.

Depois marque este passo como concluído.

## 5. Explicar aos outros como o instalar {#users}

Os utilizadores introduzem o seu repositório no formato owner/name em "Ferramentas > Opções > Suplementos > Repositórios de confiança". O Gestor de suplementos passa então a oferecer o seu suplemento e as atualizações dele. Um suplemento tem todos os direitos do utilizador, por isso diga quem é.

Depois marque este passo como concluído.

## 6. Continuar a aprender {#more}

O guia lista as regras para as versões e as outras formas de publicar.

[Abrir o guia](../../../extensibility/publishing.md)

## Saber mais {#read-more}

- [AddIns](../../../manual/addins.md)
