# Kurulum (bir kez)

Kullanıcı Claude Code'da yeni bir sohbet açıp aşağıdakini yapıştırır; kurulumu Claude yapar. Bu skill çağrıldığında
ortam hazır değilse aynı adımları uygula, her birini test et ve neyin çalıştığını raporla.

## Orijinal prompt (kelimesi kelimesine)

```
Set this computer up so you can build and render a 3D horror short in code. Do each step yourself, test it, and tell me what worked:
1. Make a folder called look-in-the-back and work only inside it.
2. Install ffmpeg, Node.js and Python if they're missing.
3. Install Playwright and use Microsoft Edge or Chrome as its browser. Check that WebGL runs on my graphics card and tell me which one it found.
4. Save a local copy of three.js in the folder.
5. Install numpy, scipy and faster-whisper for Python. You'll use them to mix the sound and check that every spoken line is clear.
6. Install the Earshot plugin from github.com/Leonxlnx/earshot and its Python package. Make one thunder crack with it as a test.
7. Show me how to save my ElevenLabs API key as an environment variable called ELEVENLABS_API_KEY. I'll type it myself. Never ask for it in this chat.
Ask me before installing anything that isn't on this list.
```

## Kontrol listesi

| Adım | Test |
|---|---|
| Klasör `look-in-the-back/` | Tüm çıktılar bunun içinde |
| ffmpeg, Node.js, Python | `ffmpeg -version`, `node -v`, `python3 -V` |
| Playwright + Chrome/Edge | Bir sayfa aç, `WEBGL_debug_renderer_info` ile GPU adını oku ve kullanıcıya söyle. Yazılım renderer (SwiftShader/llvmpipe) çıkarsa render yavaş olur; bunu belirt. |
| three.js yerel kopya | `vendor/three.module.js` (+ gerekiyorsa `examples/jsm` eklentileri) — CDN'e bağımlı olma |
| numpy, scipy, faster-whisper | Kısa bir test WAV'ını transkribe et |
| Earshot | Kullanıcının verdiği depodan kur; bir gök gürültüsü üret ve dinletilecek dosyayı göster. Üçüncü taraf koddur: kurmadan önce depoyu oku. |
| `ELEVENLABS_API_KEY` | Kullanıcıya işletim sistemine göre (macOS/Linux `~/.zshrc`/`~/.bashrc` içinde `export`, Windows `setx`) nasıl kaydedeceğini göster. Anahtarı **asla sohbette isteme.** |

## Anahtar notları

- **Tek anahtar hepsine yeter:** ElevenLabs anahtarı karakter sayfalarını, sesleri, ses efektlerini ve müziği kapsar.
  Oluştururken bunların hepsine erişimi açmasını söyle.
- **Anahtarı gizli tut:** şifre gibidir; sohbete veya prompt'a yapıştırılmaz.

## Sonra ne olur

Kullanıcı ana prompt'u (`master-prompt.md`) aynı klasörde yapıştırır. Claude üç onay noktasında durur:

| Onay | İçerik |
|---|---|
| Checkpoint 1 | Dört karakter. Beğenilmeyen şimdi yeniden yapılır; her şey bunlardan kurulur. |
| Checkpoint 2 | Plan başına bir görsel. Hikâyeyi değiştirmenin en ucuz anı. |
| Checkpoint 3 | Sesli tam film, 30fps. Kulaklıkla izlenir, düzeltmeler istenir, sonra 60fps final render alınır. |
