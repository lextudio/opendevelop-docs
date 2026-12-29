<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não edite: altere o texto no IDE. -->

# Escrever uma API Web

Responda com JSON às solicitações de outros programas e depure uma solicitação.

Este é o guia passo a passo **Escrever uma API Web** do IDE. Nele, **Ajuda > Guias passo a passo** mostra as mesmas etapas e marca o que você já fez. Ele não está na versão Web.

## 1. Criar uma API Web {#create}

Escolha "API Web do ASP.NET Core" (ASP.NET Core Web API), digite um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Adicionar um endereço {#write}

Abra Program.cs no painel "Projetos" e adicione esta linha acima de app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

A parte entre chaves é tirada do endereço, e o que você retorna vira JSON.

## 3. Testar a API {#run}

Pressione F5. O painel "Terminal" mostra o endereço do servidor, por exemplo `http://localhost:5241`. Abra-o no navegador com /hello/Ada no final. A resposta traz uma saudação e a hora.

Botão no IDE: **Iniciar depuração**

## 4. Depurar uma solicitação {#breakpoint}

Pare o programa com Shift+F5. Clique em new na sua linha, pressione F9 para definir ali um ponto de interrupção e pressione F5. Carregue o endereço de novo no navegador: o programa para e o painel "Variáveis Locais" mostra o nome. F5 envia a resposta.

## 5. Descrever a API para outras pessoas {#openapi}

Com o programa em execução, abra /openapi/v1.json no navegador. Esse documento lista todos os endereços com seus parâmetros, e outras ferramentas conseguem lê-lo. O arquivo que termina em .http tem solicitações de exemplo.

Depois marque esta etapa como concluída.

## Saiba mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
