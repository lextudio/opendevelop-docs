# HTML IntelliSense

OpenDevelop HTML dosyalarını hiçbir kurulum olmadan açar ve renklendirir. Tamamlama, üzerine gelme, hatalar, biçimlendirme ve ana hat, OpenDevelop'un yüklemediği iki şey gerektirir:

1. [Node.js](https://nodejs.org).
2. HTML dil sunucusunu içeren `vscode-langservers-extracted` npm paketi.

Razor dosyaları HTML bölümleri için aynı sunucuyu kullanır. C# desteği onsuz çalışır.

## Yükleme {#install}

Node.js'i yükleyin, ardından çalıştırın:

```bash
npm install --global vscode-langservers-extracted
```

İkisini de başlarken arayan OpenDevelop'u yeniden başlatın.

## Bulunamazsa {#if-it-is-not-found}

Masaüstünden başlattığınız bir programın `PATH` değeri terminalinizinkinden farklı olabilir. Örneğin `nvm` ile bu olur. OpenDevelop'u `node`'un çalıştığı bir terminalden başlatın veya başlatmadan önce sunucuyu kendiniz adlandırın:

```bash
export OD_HTML_LSP_BIN=/path/to/vscode-html-language-server
```

Windows'ta değişkeni `vscode-html-language-server.cmd` dosyasının tam yoluna ayarlayın. `OD_NODE_BIN` aynı biçimde Node.js programını adlandırır.

OpenDevelop'un günlüğü neyin eksik olduğunu söyler: `NodeMissing` Node.js'in bulunamadığı, `LanguageServerMissing` paketin bulunamadığı anlamına gelir.
