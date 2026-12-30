<!-- Gerado a partir do OpenDevelop por scripts/generate-walkthroughs.mjs. Não editar: altere o texto no IDE. -->

# Escrever uma API Web

Responda com JSON aos pedidos de outros programas e depure um pedido.

Este é o guia passo a passo **Escrever uma API Web** do IDE. Aí, **Ajuda > Guias passo a passo** mostra os mesmos passos e assinala os que já concluiu. Não está disponível na versão Web.

## 1. Criar uma API Web {#create}

Escolha "ASP.NET Core Web API", introduza um nome e crie a solução.

Botão no IDE: **Nova solução**

## 2. Adicionar um endereço {#write}

Abra Program.cs no painel "Projetos" e adicione esta linha acima de app.Run:

```csharp
app.MapGet("/hello/{name}", (string name) => new { Greeting = $"Hello, {name}!", Time = DateTime.Now });
```

A parte entre chavetas é retirada do endereço, e o que devolver é convertido em JSON.

## 3. Experimentar {#run}

Prima F5. O painel "Terminal" mostra o endereço do servidor, por exemplo `http://localhost:5241`. Abra-o no browser com /hello/Ada no fim. A resposta contém uma saudação e a hora.

Botão no IDE: **Iniciar depuração**

## 4. Depurar um pedido {#breakpoint}

Deixe o programa em execução. Clique em new na sua linha e prima F7 para definir aí um ponto de interrupção. Carregue outra vez o endereço no browser: o programa para e o painel "Variáveis locais" mostra o nome. F5 envia a resposta.

## 5. Descrever a API a outras pessoas {#openapi}

Com o programa em execução, abra /openapi/v1.json no browser. Este documento lista todos os endereços com os respetivos parâmetros, e outras ferramentas conseguem lê-lo. O ficheiro que termina em .http tem pedidos de exemplo.

Depois marque este passo como concluído.

## Saber mais {#read-more}

- [Web projects](../../../manual/web-projects.md)
