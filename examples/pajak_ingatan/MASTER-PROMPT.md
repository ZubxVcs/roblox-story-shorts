# MASTER PROMPT: Pajak Ingatan (Memory Tax)

Episode ke-2 channel Meridian History. Copy semua di bawah ini ke Claude Code / agent yang punya folder skill roblox-story-shorts versi 2.6.0. Kalau dijalankan di cloud chat, pakai `roblox-story-shorts-cloud` lalu minta bagian A, B, C, D nya satu per satu.

---

## 0. Prompt siap paste

```
Kamu sutradara short Roblox-style 9:16 pakai skill roblox-story-shorts v2.6.0 di folder ini.
Baca dulu: SKILL.md, PROMPT.md, references/style-guide.md, references/video-deconstruction.md,
templates/blocks.py, scripts/engine.py, examples/eraser/episode.py, dan file episode ini
examples/pajak_ingatan/naskah.txt + board.json.

EPISODE: Pajak Ingatan (Memory Tax)
DURASI: 2 menit 5 detik, 61 shot
GAYA: ritme @nitestrs, median 1,6-2,4 detik per shot

ATURAN KERAS:
1. SCENE HARUS GANTI. 7 lokasi dipakai: desa (jalan salju), pasar, menara pajak, dapur,
   meja makan, kamar, jalan salju malam. Pindah lokasi = hard cut, fungsi shot baru, set baru,
   kamera baru. DILARANG pan nyambung antar lokasi, DILARANG semua shot pakai city() yang sama
   lalu kamera cuma geser kiri-kanan.
2. KARAKTER HARUS JALAN, BUKAN NGE-SLIDE. Setelah char(), panggil walk(r,t) tiap frame.
   Kalau karakter pindah tempat pakai stride(r,t,frm,to,dur,face). Jangan pernah menggeser
   r.location.x manual. Tiap shot yang ada karakternya wajib ada gerakan: walk, stride, point,
   nod, shiver, atau arm pose. Close up pun dikasih nod atau walk amp kecil.
3. INSERT tiap 3-4 shot: mangkuk, papan pajak, cincin, pintu, jendela menara, salju.
4. UKURAN SHOT dan MOVE gak boleh sama dua kali berurutan. Board di bawah udah disusun begitu,
   ikutin, jangan diubah tanpa alasan.
5. SET BARU yang wajib ditulis di blocks.py: menara_pajak (menara batu abu, pintu kayu besar,
   ukiran tangan di atas pintu, jendela kecil, salju di atap) dan meja_makan sudah bisa pakai
   rumah_dalam. menara_pajak tulis pakai detail yang sama: material bertekstur, beberapa lapis,
   detail kecil, kamera sendiri.
6. TEKS DI DUNIA pakai text(): papan pajak di depan menara ("TAX: ONE MEMORY"), kertas kolektor
   ("PAJAK MUSIM DINGIN - NAMA: OREN"), bingkai nama di depan tiap pintu rumah.
7. CUACA: snow(n) di luar fungsi shot, snow_at(sp,t) di dalam a(t). Ada di shot desa, jalan
   malam, menara luar.
8. KAMERA: cam()/look()/push(), lensa 38-55, dof nyala, tiap shot punya posisi kamera sendiri.
9. CAPTION: 1-3 kata per cue, putih stroke hitam, lower third, keluar dari 320 px paling bawah.

KERJAKAN URUT, STOP TIAP CHECKPOINT:
A. Tulis blocks.py: builder menara_pajak + teks pajak. Jalanin scripts/check_blocks.py, lapor hasil.
B. Tulis episode.py: 61 fungsi shot sesuai board.json di bawah, SHOTS table dari 0 ke 125.4 detik.
   Tiap fungsi shot: baris pertama manggil set builder, set kamera, bikin char, return a(t) yang
   manggil walk/stride/nod/point/shiver sesuai kolom anim.
C. Render preview 16 shot yang nyakup SEMUA 7 lokasi dan minimal 4 insert:
   SHOTS=<16 nomor> PW=540 CPU=1 SP=36 blender -b --python-exit-code 1 -P episode.py -- cek
   Tile jadi satu sheet, LIHAT, cocokkan dengan references/style-guide.md, perbaiki, kirim ke gue.
D. STOP, tunggu approval. Baru pack: python3 scripts/pack.py examples/pajak_ingatan out.zip

YANG GAGAL DAN DILARANG DIULANG:
- semua shot di satu kota, kamera cuma geser kiri-kanan
- karakter digeser tanpa kaki dan tangan bergerak (nge-slide)
- satu kalimat narasi satu shot panjang 6 detik
- dua shot berurutan yang ukuran dan move-nya sama
- lokasi pindah tapi nyambung pakai pan
```

---

## 1. Cerita

Logline: di sebuah desa, Raja mengambil satu ingatan setiap musim dingin sebagai pajak. Tahun ini ibu narator membayar dengan ingatan tentang dia.

Narasi lengkap ada di `naskah.txt`, 340 kata, dengan tag emosi ElevenLabs. Struktur:

- hook: aturan pajak ingatan, disampaikan datar
- dunia: ayahnya bayar dengan hari pertama ketemu ibunya, tetangganya bayar dengan pernikahannya
- turn: musim ini giliran keluarga mereka, ibunya pergi ke menara malam-malam
- puncak: ibunya bilang "I am paying with you", pintu menara tertutup
- payoff: pagi-pagi ibunya masak bubur, lupa siapa dia, tapi tetap menyiapkan mangkuk kedua

Ending tuntas, gak cliffhanger.

## 2. Lokasi (desa 11 shot, menara 13 shot, pasar 3 shot, dapur 14 shot, meja 11 shot, kamar 5 shot, jalan_malam 4 shot)

- desa / set `jalan_salju` (siang sama malam), 11 shot
- pasar / set `pasar`, 3 shot
- menara pajak / set `menara_pajak` (BARU, wajib ditulis), 13 shot
- dapur / set `dapur`, 14 shot
- meja makan / set `rumah_dalam`, 11 shot
- kamar / set `kamar_tidur`, 5 shot
- jalan salju malam / set `jalan_salju` night, 4 shot

## 3. Cast

- narator, anak laki-laki 12 tahun, R6, `tx='c1'`, `hair='4a2b18'`, `mood` ganti happy/nervous/sad/cry, `who='f'`
- ibu, R6, `tx='c2'`, `hair='2a1a10'`, `extra=('cape',)` gak dipakai, coat abu, `who='m'`
- ayah (kenangan), R6, `tx='c3'`, `who='f'`
- tetangga, nenek-nenek shawl, R6, `tx='c4'`, `who='f'`

Blok deskripsi karakter buat prompt gambar (cloud), ditulis persis sama di semua prompt:

```
ROBLOX R6 avatar, blocky six part body, square head with stud on top, hard edges, no smooth shading,
skin #F5CD30, dark brown blocky hair, grey cloth coat, dark trousers, black boots,
height 5 studs, proportions 1:1 blocky
```

### Nama fiksi (wajib)

Nama anak di kertas pajak: *OREN*. Nama ibu: *MARA*. Dilarang memakai nama asli siapa pun, termasuk KARL atau Karel, di teks dalam dunia, kertas, papan, caption, atau prompt gambar. Blok teks kertas:

```
a cream paper notice with a red wax seal, bold clear lettering reading exactly
"PAJAK MUSIM DINGIN" on the first line and "NAMA: OREN" on the second line,
all caps, black ink, no other text, spelling exactly OREN
```

### Rambut ibu dari belakang

Ibu itu cewek muda R6. Dari belakang rambutnya rata mengikuti kepala, satu kuncir turun di tengah punggung, tengkuk kelihatan. Jangan pakai sanggul atau gumpalan bulat besar di belakang kepala.

```
ROBLOX R6 female avatar, smooth blocky hair cap that follows the skull shape, dark brown hair,
one low ponytail hanging straight down the centre of the back to mid back, thin blocky ponytail
no wider than the neck, ears half covered, back of the neck clearly visible, flat hair silhouette,
NO bun, NO high ponytail, NO big hair mass
```

### Mangkuk bubur: dua berdampingan, jangan telur

Shot s10 memang dua mangkuk (ayah masak buat dua orang), tapi harus BERDAMPINGAN di meja, bukan numpuk, dan isinya bubur gandum, bukan telur ceplok. Negative wajib: fried egg, egg yolk, sunny side up, stacked bowls, plates.

## 4. Peta shot (61 shot, 124.7 detik)

| id | waktu | lokasi | set | ukuran | move | isi layar | animasi |
|---|---|---|---|---|---|---|---|
| s01 | 0.0-2.8 | desa | jalan_salju | extreme wide | static | wide snowy village, tax tower on the far hill, smoke from chimneys, mother and boy walking up the road | stride both, slow |
| s02 | 2.8-3.9 | menara | menara_pajak | insert | push | collector's hands dropping a small glass jar into a cart of glowing jars | none |
| s03 | 3.9-5.6 | pasar | pasar | medium | pan | market stalls, mother and boy walking between them, breath fog, boots in snow | stride both |
| s04 | 5.6-8.4 | desa | jalan_salju | wide | tilt up | long queue of villagers on the snow road to the tower, arms wrapped, heads down | walk idle |
| s05 | 8.4-9.8 | menara | menara_pajak | medium | static | father and his boy at the tower door, father holding a paper slip, stepping forward | stride father |
| s06 | 9.8-11.1 | dapur | dapur | insert | push | empty bowl on a wooden table, steam long gone | none |
| s07 | 11.1-13.9 | desa | jalan_salju | extreme wide | dolly back | the tower tall over the roofs, flag snapping, birds crossing | none |
| s08 | 13.9-16.6 | pasar | pasar | wide | pan | broom pushing snow off the stones, no face, only boots and broom | sweep |
| s09 | 16.6-19.4 | dapur | dapur | medium | static | father at the stove stirring a pot, back to camera, then stepping to the table | stride father |
| s10 | 19.4-21.1 | dapur | dapur | close up | handheld | two bowls on the counter, hands ladling porridge into both | idle |
| s11 | 21.1-23.9 | meja | rumah_dalam | over the shoulder | push | father walking from the kitchen holding a bowl in both hands, sets it in the middle | stride father |
| s12 | 23.9-25.2 | meja | rumah_dalam | close up | static | father's face over the bowl, eyes down, a slow nod | nod |
| s13 | 25.2-27.3 | desa | jalan_salju | medium | pan | old woman in a shawl walking past her gate, brushing snow off a small wooden box | stride woman |
| s14 | 27.3-30.1 | kamar | kamar_tidur | insert | push | open box on a dresser, a ring inside, her hand closing the lid | none |
| s15 | 30.1-32.8 | kamar | kamar_tidur | close up | static | her face in window light, confused, a slow nod | nod |
| s16 | 32.8-35.6 | menara | menara_pajak | wide | tilt up | tower door with a stone carving of a hand over a jar | none |
| s17 | 35.6-37.3 | menara | menara_pajak | extreme close up | static | snow landing on the stone fingers of the carving | none |
| s18 | 37.3-40.0 | pasar | pasar | medium | handheld | the queue in silence, a man looking at his boots, a woman holding her child's hand | walk idle |
| s19 | 40.0-41.8 | desa | jalan_salju | extreme wide | static | the same village in heavier snow, the tower clock, thinner line of people | none |
| s20 | 41.8-44.5 | desa | jalan_salju | wide | pan | the line walking, legs striding, heads down, one behind the other | stride all |
| s21 | 44.5-46.6 | desa | jalan_salju | insert | push | three pairs of hands: a jar, a wedding ring, a folded ribbon | none |
| s22 | 46.6-48.6 | meja | rumah_dalam | medium | static | boy at the table, mother standing, the collector's paper between them | idle |
| s23 | 48.6-51.4 | dapur | dapur | wide | push | mother standing at the counter with the paper, the boy in the doorway | idle |
| s24 | 51.4-52.8 | dapur | dapur | close up | static | her eyes on the paper, fingers tightening, one breath | walk idle |
| s25 | 52.8-55.5 | dapur | dapur | medium | handheld | she turns to the boy, half a smile, one step toward him | stride mother |
| s26 | 55.5-58.3 | dapur | dapur | extreme close up | static | her hands folding the paper into a small square | none |
| s27 | 58.3-61.0 | kamar | kamar_tidur | wide | push | dark bedroom, the boy sits up, the door gap glowing from the hallway | idle |
| s28 | 61.0-62.2 | kamar | kamar_tidur | insert | static | bare feet on the cold floor, walking toward the light | stride |
| s29 | 62.2-64.9 | jalan_malam | jalan_salju | extreme wide | static | night snow road, one small figure walking away, the tower lit behind | stride mother |
| s30 | 64.9-66.3 | jalan_malam | jalan_salju | medium | pan | the mother from behind, grey coat, boots stepping, arms swinging | stride mother |
| s31 | 66.3-67.5 | dapur | dapur | medium | handheld | the boy runs out of the kitchen door into the snow, arms pumping, the door swinging behind him | run |
| s32 | 67.5-68.6 | jalan_malam | jalan_salju | extreme close up | static | his hand grabbing the gate, breath in the cold air | none |
| s33 | 68.6-70.3 | jalan_malam | jalan_salju | wide | pan | the boy running hard, the mother small ahead, both moving | run+stride |
| s34 | 70.3-73.1 | menara | menara_pajak | wide | dolly back | the tower door huge, the mother small at its threshold, the boy running up | run boy |
| s35 | 73.1-75.5 | menara | menara_pajak | close up | static | her hand on his cheek, snow on her sleeve | idle |
| s36 | 75.5-78.2 | meja | rumah_dalam | insert | static | at home the second bowl steams on the table, the chair behind it empty, nobody there | none |
| s37 | 78.2-80.7 | menara | menara_pajak | extreme close up | static | her lips close, her breath, her hand still on his face | idle |
| s38 | 80.7-82.0 | dapur | dapur | medium | push | the boy's chair at the kitchen table, one bowl still steaming, nobody sitting in it | none |
| s39 | 82.0-83.2 | menara | menara_pajak | close up | push | his eyes widen, a nod | nod |
| s40 | 83.2-84.3 | menara | menara_pajak | insert | tilt down | the paper slip in his hand, his own name in ink | none |
| s41 | 84.3-87.1 | menara | menara_pajak | medium | static | the mother walking to the door, hand on the wood, one step | stride mother |
| s42 | 87.1-89.8 | desa | jalan_salju | extreme wide | static | from the village, the tower window lights up pale blue as the jar is carried up | none |
| s43 | 89.8-91.2 | menara | menara_pajak | wide | dolly back | the heavy door swinging shut, the light narrowing, the boy small | none |
| s44 | 91.2-92.4 | menara | menara_pajak | insert | static | the bolt sliding shut | none |
| s45 | 92.4-95.1 | menara | menara_pajak | extreme wide | static | the boy alone in front of the grey door, snow falling | shiver |
| s46 | 95.1-96.3 | desa | jalan_salju | close up | tilt up | the lit tower window over the roofs, one small light moving behind the glass | none |
| s47 | 96.3-99.0 | dapur | dapur | wide | push | morning light, the mother at the stove stirring | idle |
| s48 | 99.0-100.2 | dapur | dapur | insert | static | porridge rolling in the pot | none |
| s49 | 100.2-101.5 | dapur | dapur | medium | pan | she lifts the pot and pours and pours, two bowls filling | idle |
| s50 | 101.5-103.3 | meja | rumah_dalam | over the shoulder | static | her hands placing one bowl, then the second | idle |
| s51 | 103.3-104.4 | meja | rumah_dalam | close up | static | her hands freeze, one brow drops | none |
| s52 | 104.4-107.2 | meja | rumah_dalam | close up | push | her face, confusion, she leans back | nod |
| s53 | 107.2-108.3 | kamar | kamar_tidur | insert | static | the boy's empty bed in morning light, quilt thrown back, snow on the windowsill | none |
| s54 | 108.3-111.1 | meja | rumah_dalam | medium | static | her hand sliding the bowl over the wood, the boy's hand taking it | idle |
| s55 | 111.1-112.2 | meja | rumah_dalam | close up | static | two hands on the bowl, one young, one old | none |
| s56 | 112.2-114.6 | meja | rumah_dalam | over the shoulder | static | the mother's eyes on the boy, polite and empty, a small nod | nod |
| s57 | 114.6-117.4 | dapur | dapur | wide | static | night, the mother setting a bowl on the table, the boy walking in from the doorway | stride boy |
| s58 | 117.4-118.5 | dapur | dapur | insert | tilt up | two bowls upside down on the shelf, two spoons | none |
| s59 | 118.5-120.9 | meja | rumah_dalam | medium | static | the boy eating alone, the mother's chair empty, a full bowl in front of it | idle |
| s60 | 120.9-123.4 | desa | jalan_salju | extreme wide | pan | morning village, the boy walking down the road, the tower behind him, birds | stride boy |
| s61 | 123.4-124.7 | desa | jalan_salju | close up | push | the boy's face, a small smile, a nod to camera, snow in the last frame | nod |

## 5. Aturan animasi (ini yang bikin karakter gak nge-slide)

Fungsi baru di `scripts/engine.py` v2.6.0. Kaki sekarang punya pivot di pinggul (`LEGS`), tangan di bahu (`ARMS`).

- `walk(r, t, amp=.55, speed=6)` : jalan di tempat. Kaki gantian, tangan ayun lawan arah, badan naik turun 6 cm. Panggil tiap frame buat karakter yang berdiri.
- `stride(r, t, frm, to, dur, face=...)` : jalan dari titik A ke B. Ritme langkah dikunci ke jarak, jadi kaki gak skating. Di akhir langkah kaki balik ke nol.
- `legs(r, t)` : cuma kaki. `arm(r, i, v)` : pose tangan tetap (0 kanan, 1 kiri, -1.3 lurus depan, +0.6 ke belakang).
- `point(r, i, t, at, dur=1.4)` : nunjuk. `nod(r, t)` : manggut. `shiver(r, t)` : gemetar, buat dingin atau nangis. `swing(r, t)` : goyang santai.

Contoh shot yang bener:

```python
def s30():
    jalan_salju(True, seed=7)
    cam((2.5,-8,4.2),(0,2,3.2),44,(0,2,3.4),.45)
    m = char(0,1,0, tx='c2', mood='sad', who='m')
    def a(t):
        stride(m, t, (0,1), (0,5), 2.2, face=3.14159)
        shiver(m, t)
    return a
```

Salah:

```python
    def a(t):
        m.location.y = 1 + t * 1.8     # DILARANG, karakter nge-slide tanpa langkah
```

## 6. Caption

1-3 kata per cue, teks persis narasi, potong di kata yang ditekan. Contoh awal:

```
1
00:00:00,000 --> 00:00:02,300
in this village

2
00:00:02,300 --> 00:00:05,100
the king takes

3
00:00:05,100 --> 00:00:07,400
one memory as tax
```

## 7. Rencana suara

- musik: satu bed pelan biola dan cello di -22 dB di bawah narasi, naik dikit di menit terakhir
- efek: angin salju (desa), pintu kayu berat (menara), mangkuk kena meja (meja makan), langkah kaki di salju (jalan malam)
- narasi: ElevenLabs v4, stability 30, 16 tag emosi

## 8. Kalau dijalanin di cloud (tanpa Blender)

Pakai skill `roblox-story-shorts-cloud`. Keluaran: script (udah ada), board 61 baris (udah ada), 61 prompt gambar 9:16 dengan blok karakter dan blok lokasi disalin persis, caption SRT, rencana suara. Di board, kolom animasi diterjemahkan jadi pose: "mid stride, one boot forward, arms swinging" dan seterusnya.
