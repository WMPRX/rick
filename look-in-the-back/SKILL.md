---
name: look-in-the-back
description: Kağıt kukla (papercraft puppet) karakterli, dikey (1080x1920) kısa korku filmini tamamen kodla üretir — three.js ile gerçek 3D set, Playwright ile kare kare render, ElevenLabs ile karakter sayfaları + sesler + efekt + müzik, Earshot ile yağmur/gök gürültüsü, faster-whisper ile replik netlik kontrolü, ffmpeg ile MP4. "Look In The Back" filminin iş akışıdır; 3 onay noktası (karakterler, storyboard, 30fps taslak) ile ilerler. Kullanıcı bu filmi yeniden yapmak, aynı yöntemle kendi korku/gerilim kısasını (horror short, paper puppet, stop-motion look, jump scare) çekmek ya da bu kurulum/prompt'u uyarlamak istediğinde kullan. AI video kullanmaz.
---

# Look In The Back — kodla kağıt kukla korku kısası

47 saniyelik, dikey, 1080x1920 bir korku kısası: fırtınalı bir orman yolunda Mark ile Ana'nın arabasının önüne
aynı adam tekrar tekrar atlar. Onu tehlike sanırlar; oysa adam onları arka koltukta oturan şeye karşı uyarmaktadır.
Her şey kodla yapılır: kuklalar, araba, fırtına, kameralar, render ve ses miksi. **AI video, Blender, After Effects
veya kamera kullanılmaz.**

Kaynak: @Aygramm_ — "How I made this with Claude" (6 sayfalık iş akışı PDF'i).

Dosyalar:

| Dosya | İçerik |
|---|---|
| `references/setup.md` | Bir kerelik kurulum prompt'u ve kontrol listesi |
| `references/master-prompt.md` | Filmi kuran ana prompt (orijinal, kelimesi kelimesine) — STORY / SHOTS / CAST / PUPPETS / LOOK / VOICES / SOUND / FINISH |
| `references/fix-notes.md` | "Bir şey yanlış görünüyorsa" düzeltme notları + kendi hikâyeni yazma kalıbı |

## Ne zaman ve nasıl

1. **Kurulum yapılmadıysa** önce `references/setup.md`'yi uygula (klasör, ffmpeg/Node/Python, Playwright + WebGL
   kontrolü, yerel three.js, numpy/scipy/faster-whisper, Earshot, ElevenLabs anahtarı). Listede olmayan hiçbir şeyi
   kullanıcıya sormadan kurma.
2. **Hikâyeyi belirle.** Kullanıcı orijinal filmi istiyorsa `references/master-prompt.md` aynen spesifikasyondur.
   Kendi hikâyesini istiyorsa yalnızca **STORY, SHOTS ve CAST** bloklarını değiştir; PUPPETS, LOOK, VOICES, SOUND,
   FINISH aynen kalır (bkz. `references/fix-notes.md` → "Kendi hikâyeni anlat").
3. Aşağıdaki aşamaları sırayla yürüt; **her CHECKPOINT'te dur ve kullanıcının onayını bekle.**

## Değişmez kurallar

- Yalnızca proje klasörünün (`look-in-the-back/` veya kullanıcının verdiği klasör) içinde çalış.
- **Kredi harcayan her çağrıdan önce** (ElevenLabs görsel, ses, SFX, müzik) neyi kaç kez üreteceğini ve tahmini
  maliyeti söyle, onay al. Yeniden çekimler için kredi bırakılmasını hatırlat.
- ElevenLabs anahtarını **asla sohbette isteme**; `ELEVENLABS_API_KEY` ortam değişkeninden oku. (Anahtarı ağ
  proxy'si enjekte eden bulut oturumlarında, istemci zorunlu tutarsa sahte bir değer ver.) Model adları, uç noktalar
  ve parametreler için varsayım yapma; ElevenLabs API belgelerinden doğrula, istenen model yoksa en yakın güncel
  modeli öner ve kullanıcıya sor.
- **Her değer film zamanının (t, saniye) bir fonksiyonudur.** Hiçbir animasyon `requestAnimationFrame` deltasına,
  `Math.random()`'a veya önceki kareye bağlı olmaz; rastgelelik `t`'den türetilmiş tohumlu gürültüdür. Böylece her
  kare tek başına render edilebilir, paralel render ve yeniden çekim tutarlıdır.

## Aşamalar

### 1. CAST → CHECKPOINT 1

- ElevenLabs görsel API'si ile (PDF'te: GPT Image 2.6, 16:9, 2K, yüksek kalite) **4 karakter sayfası** üret: önden,
  üç çeyrek, yandan, arkadan + bir poz. Dört sayfada da aynı stil satırı:
  `handmade papercraft puppet on a stop-motion set, slim paper-block body, tall narrow box head, folded card limbs with visible joints, printed flat face, plain grey background, soft light, no text`
- Karakter tanımları `references/master-prompt.md` → CAST.
- Kullanıcının sevdiği başka bir görsel üreteci varsa onu kullanabilir.
- **CHECKPOINT 1:** sayfaları göster. Her şey bunlardan kurulduğu için beğenilmeyenleri şimdi yeniden üret.

### 2. PUPPETS + LOOK → CHECKPOINT 2

**Kuklalar** (düz resimden kuklaya):
- Sayfaları kırp, kutulardan kurulu 3D kuklalara doku olarak sar. Eklemler: omuz, dirsek, kalça, diz, boyun, parmaklar.
- **Hareketli yüzler:** Mark, Ana ve adamın basılı yüzlerini sil; gözleri, göz kapaklarını, kaşları ve ağzı kodla
  çiz (canvas doku veya ayrı düzlemler). Böylece gözler bir şeyi takip eder, ağız sese oturur.
- **Bir yüzü yanlış bırak:** "Şey" kağıt kafasına yapıştırılmış fotoğraf gibi yüzünü korur; çenesi yırtılarak açılır.
  Herkes çizilmişken onun fotoğraf yüzü "bir şeyler ters" hissini verir.
- **İnce tut:** uzun dar kafalar, uzun ince uzuvlar el yapımı kukla gibi görünür. Tıknaz küpler blok oyunu gibi görünür.

**Görünüm:**
- Işık yalnızca farlar, kırmızı gösterge paneli, tavan lambası ve şimşekten gelir.
- Yoğun sis, yağmur çizgileri, sıçramalar, camda damlalar ve onları silen silecekler.
- Alan derinliği, film greni, karanlık köşeler (vinyet).
- **Gerçek hareket bulanıklığı:** her kare, kare aralığı içindeki **8 anın ortalaması** (ör. `t + k/(8·fps)`,
  k=0..7; birikim render hedefinde ortala).
- Önemli olanı her planda bir şimşek çakmasıyla göster; kamera her planda hareket etsin.

**Render altyapısı (önerilen yapı):**
- `index.html` + yerel three.js; sayfa `window.renderFrame(t)` (8 alt örnekli) ve `window.ready` sunar.
- Playwright (Chrome/Edge, WebGL açık) sayfayı açar, her kare için `renderFrame` çağırır, canvas'ı PNG olarak
  `frames/` içine kaydeder. Kare aralıkları paralel işlenebilir.
- ffmpeg kareleri ve miksi MP4'e çevirir (`-c:v libx264 -pix_fmt yuv420p -crf 16`, ses AAC).

**CHECKPOINT 2:** her plan için bir kare; hepsi **tek bir storyboard görselinde**, her karenin altında zamanı,
repliği ve sesleri. Hikâyeyi değiştirmenin en ucuz anı budur.

### 3. VOICES + SOUND → CHECKPOINT 3

**Sesler (ElevenLabs):**
- Model `eleven_v4`, stability 0, style 0.9.
- Her replik oyunculuk notlarıyla başlar: `[panting, voice shaking]`, `[trembling, horrified]` vb.; vurgulanan kelime
  BÜYÜK HARF.
- Her replik için **2 çekim**; anlaşılır kalan en duygusal olanı tut.
- Ağızları ElevenLabs zaman damgalarından (karakter/kelime hizalaması) hareket ettir.
- "Şey" için ham bir çığlık, perdesi aşağı çekilmiş.

**Ses tasarımı:**
- ElevenLabs SFX: korna, patinaj, motor, rüzgâr, tiz çığlık, çarpma, kağıt yırtılması.
- ElevenLabs müzik: ~40 sn skor — alçak drone, kazınan çello, ince tiz kemanlar, **davul yok**.
- Earshot: yağmur ve gök gürültüsü. Her gök gürültüsü kendi şimşeğinin **hemen ardından** gelir.
- Repliklerin altında her şeyi kıs (ducking; numpy/scipy ile miks).
- Korkudan önceki son şimşek **gök gürültüsüz** kalır; çığlıktan önce **yarım saniye her ses kesilir**.

**CHECKPOINT 3:** sesli, tam 30fps kurgu. Kullanıcıya kulaklıkla izlemesini öner, düzeltmeleri al
(`references/fix-notes.md`).

### 4. FINISH

60fps render al. "Bitti" demeden önce şunları **doğrula ve raporla**:

- [ ] Hiçbir kare titremiyor (ardışık kareler arası parlaklık sıçramalarını ölç; kasıtlı şimşekler hariç).
- [ ] faster-whisper ile miksin transkripti her repliği doğru okuyor (yanlış okunan replik = yeterince net değil →
      altındaki her şeyi kıs, yeniden miksle).
- [ ] Çığlık, yüzün lense geldiği kareyle **aynı karede** başlıyor.
- [ ] Ses hiçbir yerde clip olmuyor (tepe < 0 dBFS, tercihen ≤ -1 dBTP).

Teslim: **MP4** + **kapak görseli**.
