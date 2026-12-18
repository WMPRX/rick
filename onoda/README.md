# Onoda: Son Asker — Ricks Clips Short (Türkçe)

Vertical 1080x1920, 30 fps, 82 s, one continuous camera take, built with `ricks-clips-kit`.
Story: Norio Suzuki (24, unarmed) finds Lt. Hiroo Onoda in the Lubang jungle in 1974 and brings his old commander back.

| File | Role |
|---|---|
| `cast_onoda.py` | Character art (Onoda w/ double-wide rifle arm layers, Suzuki, Taniguchi bookseller + uniform, two students, US marine, JP searcher) |
| `fx_onoda.py` | Sprites: target polaroids (asker / panda / Kocaayak), leaflet, muzzle flash, foliage, flames, moon, kanji shop signs, book wall |
| `w_onoda.py` | World: Tokyo shotengai + university gate + bookshop, sea + WWII wreck, Lubang island (jungle, clearing, hideout, tent, campfire), aircraft |
| `c_onoda.py` | `Char` from the kit + wide arm cards, `hide/show/tele/facing` helpers |
| `s_onoda.py` | The take: camera BEATS (whips + flights), lighting looks (dusk/day/night/dawn), all performances and effects |
| `l_onoda.py` | Kit lights without the volume fog (CPU EEVEE) |
| `assemble.py` | Joins kit parts + the above into `build/build_onoda_<tag>.py` |
| `post_onoda.py` | Grade, Turkish captions from `audio/words.py`, ElevenLabs SFX bus, music ducked under the voice, -14 LUFS |
| `audio/` | `voice_doga.mp3` (ElevenLabs eleven_v4, voice "Doga"), `align_doga.json`, `words.py`, `music.mp3` (ElevenLabs music), `sfx/*.mp3` |

```bash
ln -sfn $PWD/../ricks-clips-kit/kit /home/claude/kit; ln -sfn $PWD/../ricks-clips-kit /home/claude/oil
B=build; mkdir -p $B/assets/ch $B/assets/fx
python3 cast_onoda.py $B/assets/ch
(cd $B/assets && python3 /home/claude/kit/fx.py && python3 ../../fx_onoda.py)
python3 assemble.py f1
cd build && blender -b --factory-startup -y -P build_onoda_f1.py -- stills f1 1:300,1:1530
blender -b --factory-startup -y -P build_onoda_f1.py -- anim f1 0-1229 &   # Blender 4.0 EEVEE, ~5 s/frame on 4 CPU cores
blender -b --factory-startup -y -P build_onoda_f1.py -- anim f1 1230-2459 &
cd .. && python3 post_onoda.py build/render onoda_final.mp4
```
