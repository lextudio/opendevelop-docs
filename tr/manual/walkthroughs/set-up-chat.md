<!-- scripts/generate-walkthroughs.mjs tarafından OpenDevelop’tan oluşturuldu. Düzenlemeyin: metni IDE’de değiştirin. -->

# Sohbeti ayarlayın

Codex, Claude Code veya OpenCode'u "Sohbet" penceresine bağlayın.

Bu, IDE’deki **Sohbeti ayarlayın** adım adım kılavuzudur. IDE’de **Yardım > Adım Adım Kılavuzlar** aynı adımları gösterir ve yaptıklarınızı işaretler.

## 1. Bir komut satırı aracı yükleyin {#install}

"Sohbet", kendi yüklediğiniz bir araçla çalışır. Bir tanesi yeterlidir. Bilgisayarınızda Node.js varken "Terminal" panelini açın ve istediğiniz satırı çalıştırın.

Codex:

```bash
npm install -g @openai/codex
```

Claude Code:

```bash
npm install -g @anthropic-ai/claude-code
```

OpenCode:

```bash
npm install -g opencode-ai
```

## 2. Oturum açın {#sign-in}

Aracınızın satırını "Terminal" panelinde çalıştırın ve sorularını yanıtlayın:

```bash
codex login
claude auth login
opencode auth login
```

Gönderdikleriniz, bu aracın koşulları uyarınca aracın hizmetine iletilir.

## 3. Aracı "Sohbet" içinde seçin {#open}

"Sohbet" penceresini açın ve ajan listesinden aracınızı seçin. "yüklü değil" yazıyorsa yeni aracı bulması için OpenDevelop'u yeniden başlatın.

IDE’deki düğme: **Sohbeti Aç**

## 4. Bir şey sorun {#ask}

Bir çözüm açın, "Bu proje ne yapıyor?" gibi bir soru girin ve Ctrl+Enter tuşlarına basın. Ajan dosya değiştirmek veya komut çalıştırmak isterse sizden izin isteyebilir.

## 5. Kodunuzu tamamlamasını isteyin {#complete}

Bir düzenleyicide öneri istemek için Alt+\\ tuşlarına, kabul etmek için Tab tuşuna basın. Bunun ajanı ve modeli "Araçlar > Seçenekler > Metin Düzenleyicisi > Yapay Zekâ Tamamlama" altındadır.

## Daha fazla bilgi {#read-more}

- [Chat and AI code completion](../../../manual/chat.md)
