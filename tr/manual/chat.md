# Sohbet ve yapay zekâ ile kod tamamlama

Sohbet penceresi OpenDevelop'un bir parçasıdır. Bir yapay zekâ modeliyle birlikte gelmez. Kendiniz yükleyip oturum açtığınız Codex, Claude Code ve OpenCode komut satırı araçlarıyla çalışır. Gönderdiğiniz şey ve çevresindeki kod, kullandığınız aracın hizmetine, onun koşulları altında gider.

<!-- walkthroughs: written by scripts/generate-walkthroughs.mjs -->
Adımları IDE’de izlemek için adım adım kılavuz kullanın: [Sohbeti ayarlayın](walkthroughs/set-up-chat.md).
<!-- /walkthroughs -->

## Sohbet {#chat}

**Görünüm > Sohbet** ile açın. Modeli, modelde varsa akıl yürütme çabasını ve hızlı kipini seçebilirsiniz. Ajan çalışırken başka bir ileti gönderebilirsiniz: yanıtı yönlendirebilir, sırada bekleyebilir veya yanıtı durdurup hemen gidebilir.

Ajanlar IDE'nin bildiklerini okuyabilir: kaydetmediğiniz değişiklikleriyle açık belgeyi, **Hata Listesi**'ni, çözümü, duraklatılmış bir programın çağrı yığınını ve değişkenlerini ve son test sonuçlarını. Bu yolla derleme veya test çalıştırması başlatamazlar. Bir ajanın okuduğu şey, iletileriniz gibi aracının hizmetine gider.

Ayrıca **Araçlar > Seçenekler > Araçlar > MCP Sunucuları** altından ajanların hepsine bir kez kendi MCP sunucularınızı verebilirsiniz. Açık çözümün klasöründeki bir `.mcp.json` dosyası, [klasöre güvendiğinizde](workspace-trust.md) sunucularını ekler. Bunu denemedim.

## Yapay zekâ ile kod tamamlama {#ai-code-completion}

Sohbet'te seçtiğiniz ajan, imleçte kod önerebilir. Öneri istemek için **Alt+\\**, kabul etmek için **Tab** tuşuna basın. Yazarken öneriler varsayılan olarak kapalıdır. Tamamlama için başka bir ajan veya model kullanmak üzere **Araçlar > Seçenekler > Metin Düzenleyicisi > Yapay Zekâ Tamamlama** sayfasını açın.

## Neler denendi {#what-was-tried}

Apple silicon işlemcili macOS'ta, 6.0.0'ın bir test sürümüyle, IDE'nin otomasyonu aracılığıyla: **Görünüm > Sohbet** vardır ve bir C# dosyasının düzenleyicisi Sohbet'in tamamlama kaynağını sunar. İleti göndermedim veya öneri istemedim; bu yüzden bu sayfadaki diğer her şey sürüm notlarından gelir. Windows ve Linux denenmedi.
