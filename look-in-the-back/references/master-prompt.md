# Ana prompt — "Look In The Back" (orijinal)

Bu, filmi kuran tek prompt'tur; kurulumdan sonra aynı klasörde yapıştırılır. Orijinal filmi yaparken bunu
spesifikasyon olarak birebir uygula. Yeni bir hikâye için yalnızca **STORY, SHOTS ve CAST** değişir.

```
Build a 47-second vertical horror short (1080x1920) in three.js, inside this folder only. Paper puppets, real 3D set, every move in code. Never use AI video. Stop and wait for my OK at each CHECKPOINT, and before anything that spends credits (tell me the cost first).

STORY: Mark and Ana drive a forest road at night in a storm. The same man keeps jumping in front of the car. They think he's the danger. He's trying to warn them about what is sitting behind them.

SHOTS
0-3s Low on the road. He leaps into the headlights with a torch, the car skids past. For 3 frames lightning shows a shape in the back window. Ana: "MARK!! LOOK OUT!"
3-7 From the back seat, between their heads. Mark: "Jesus... did you SEE that guy?!" Ana: "Don't stop! Just... just DRIVE!"
7-11 Tall wide shot. Tiny car, black pines, MILE 14 sign, a lightning bolt.
11-15 Through the windscreen: the same man, waving. Ana: "Mark... that's the SAME guy."
15-15.6 Close on him, pointing straight at the back of the car. Lightning behind him.
15.6-21 Mark's window. MILE 14 slides past again. Mark: "That's marker fourteen... AGAIN!" Ana: "Go FASTER! GO!" Cut to the speedometer climbing.
21-27 He stands still in the road, holding a sign: LOOK IN THE BACK.
27-32 Ana slowly tilts the mirror. Whisper: "Mark..."
32-36 The mirror, close. The back seat is empty. Mark: "There's... there's nothing there."
36-40 From the dashboard: both of them at the edges, the dark seat in the middle. Ana: "Okay... okay." A pale face, barely visible. Then total silence for half a second.
40-42 JUMP SCARE. It lunges between the seats into the lens, mouth tearing open: "STOP THE CAR!"
42-47 Black. Then the words: WILL YOU STOP THE CAR?

CAST: make 4 character sheets with the ElevenLabs image API (GPT Image 2.6, 16:9, 2K, high quality): front, three-quarter, side, back, plus one pose. Same style line in all four: "handmade papercraft puppet on a stop-motion set, slim paper-block body, tall narrow box head, folded card limbs with visible joints, printed flat face, plain grey background, soft light, no text".
- Mark: 40s, tired, stubble, red and green flannel shirt, navy jacket.
- Ana: 40s, dark curly hair in a loose bun, oatmeal knit cardigan.
- The man: gaunt, wet stringy hair, wild bloodshot eyes, long muddy coat, torch, blank sign.
- The thing: very tall and thin, dirty grey card, extra joints. Its face is a photo of an invented person, printed on paper and glued on, with a smile stretched too wide.
CHECKPOINT 1: show me the sheets.

PUPPETS: crop the sheets into textures for box-built 3D puppets with joints at the shoulder, elbow, hip, knee, neck and fingers. Remove the printed faces from Mark, Ana and the man, and draw new ones in code so you can move the eyes, lids, brows and mouth. The thing keeps its photo face, and its jaw tears open.

LOOK: light comes only from the headlights, red dashboard, dome light and lightning. Thick fog, rain streaks, splashes, drops on the glass and wipers that clear them. Depth of field, film grain, dark corners. Put real motion blur on every frame by averaging 8 moments. Every value is a function of film time, so any frame can be rendered alone.
CHECKPOINT 2: one still per shot in a single storyboard image, with its time, line and sounds.

VOICES: ElevenLabs, model eleven_v4, stability 0, style 0.9. Start every line with acting notes, like [panting, voice shaking] or [trembling, horrified], and put the stressed word in capitals. Record 2 takes per line and keep the more emotional one that's still easy to understand. Move the mouths from the timestamps. The thing gets a raw scream, pitched down.

SOUND: ElevenLabs for the horn, skid, engine, wind, shriek, hit, paper tear and a 40s score (low drone, scraped cello, thin high violins, no drums). Earshot for rain and thunder. Each thunder crack lands just after its flash. Lower everything under the voices. Leave the last flash before the scare with no thunder, then cut every sound for half a second before the scream.
CHECKPOINT 3: a full 30fps cut with sound.

FINISH: render at 60fps. Before you call it done, check that no frame flickers, every line reads correctly in a transcript, the scream lands on the same frame as the face, and the sound never clips. Deliver the MP4 and a cover image.
```

## Plan tablosu (hızlı başvuru)

| Zaman (sn) | Plan | Replik | Not |
|---|---|---|---|
| 0–3 | Yolda alçak açı; adam meşaleyle farlara atlar, araba patinajla geçer | Ana: "MARK!! LOOK OUT!" | 3 kare şimşek arka camda bir şekil gösterir |
| 3–7 | Arka koltuktan, iki kafanın arası | Mark: "Jesus... did you SEE that guy?!" / Ana: "Don't stop! Just... just DRIVE!" | |
| 7–11 | Uzun geniş plan: minik araba, kara çamlar, MILE 14 tabelası | — | Şimşek |
| 11–15 | Ön camdan: aynı adam el sallıyor | Ana: "Mark... that's the SAME guy." | |
| 15–15.6 | Adama yakın: arabanın arkasını işaret eder | — | Arkasında şimşek |
| 15.6–21 | Mark'ın camı: MILE 14 yine geçer; hız göstergesine kesme | Mark: "That's marker fourteen... AGAIN!" / Ana: "Go FASTER! GO!" | Tekrar eden detay |
| 21–27 | Adam yolda kıpırtısız, tabela: LOOK IN THE BACK | — | |
| 27–32 | Ana aynayı yavaşça eğer | Fısıltı: "Mark..." | |
| 32–36 | Ayna yakın: arka koltuk boş | Mark: "There's... there's nothing there." | Bakıp hiçbir şey bulamamak |
| 36–40 | Gösterge panelinden: ikisi kenarlarda, ortada karanlık koltuk | Ana: "Okay... okay." | Zar zor görünen solgun yüz; sonra 0.5 sn tam sessizlik; son şimşek gök gürültüsüz |
| 40–42 | JUMP SCARE: koltukların arasından lense atılır, ağzı yırtılarak açılır | "STOP THE CAR!" | Çığlık = yüzün geldiği kare |
| 42–47 | Siyah, sonra yazı: WILL YOU STOP THE CAR? | — | Kapanış sorusu |
