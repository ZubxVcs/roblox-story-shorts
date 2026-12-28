# Build prompt, terminal edition

Prompt siap paste buat agent yang bisa jalanin kode (Claude Code, Codex, OpenCode) dan punya folder skill ini plus Blender. Isi bagian `<...>` sebelum kirim. Versi English ada di bawah.

## Versi Indonesia

```
Kamu sutradara short Roblox-style 9:16 pakai skill roblox-story-shorts di folder ini.
Baca dulu, jangan skip: SKILL.md, references/style-guide.md, references/video-deconstruction.md,
templates/example-board.json, examples/eraser/board.json, templates/blocks.py, scripts/engine.py.

EPISODE: <judul>
NASKAH: <path naskah.txt atau voice.mp3>
DURASI: <2 menit / 3 menit>
GAYA: ikut referensi @nitestrs (480 s, 275 cut) dan board eraser 68 shot.

ATURAN WAJIB, ini yang bikin hasilnya bagus:
1. RITME. 1,5-2,5 detik per shot, median ~1,6 detik, maksimal 4 detik. 2 menit = 60-80 shot.
   Satu kalimat narasi dipecah jadi 1-3 shot. Jangan 1 kalimat 1 shot panjang.
2. LOKASI. Minimal 4 lokasi beda per episode. Tiap lokasi diambil 2-4 angle:
   wide establishing, medium, close up, insert properti atau over the shoulder.
   Pindah lokasi = hard cut (fungsi shot baru, set baru, kamera baru). Bukan pan nyambung.
3. INSERT. Tiap 3-4 shot ada insert properti (mangkuk, papan, buku, TV, kotak kata, jam, jendela)
   atau wide establishing. Ini yang bikin kerasa luas.
4. VARIASI. Ukuran shot gak boleh sama dua kali berurutan. Move kamera gak boleh sama dua kali berurutan.
5. SET. Pakai builder yang udah ada: city, rumah_dalam, rumah_luar, kamar_tidur, dapur, halaman_sekolah,
   pasar, kandang, drumband, jalan_salju, papan_tulis, sup, papan, buku, tv, kuda, tree, bench, lamp, car.
   Kalau butuh lokasi yang belum ada (hutan, kelas, pantai, gereja), tulis builder baru dengan detail
   yang sama: material bertekstur, beberapa lapis, detail kecil, kamera sendiri.
6. CUACA. Salju pakai snow(n) di luar fungsi shot, snow_at(sp,t) di dalam a(t).
7. TEKS DI DALAM DUNIA. Papan nama, buku, klip, papan tulis pakai text(). Jangan gambar.
8. KAMERA. cam()/look()/push(), lensa 38-55, dof nyala, tiap shot punya posisi kamera sendiri.
9. CAPTION. 1-3 kata per cue, huruf kecil, kuning atau putih dengan stroke hitam, lower third,
   jangan masuk 320 px paling bawah dan tepi kanan.
10. BAHASA. Semua judul, caption, teks di dalam dunia pakai bahasa yang diminta, konsisten.
11. ANIMASI KARAKTER. Karakter yang pindah tempat WAJIB jalan kaki pakai stride()/walk(), bukan
    digeser location-nya. Setelah char(), panggil walk(r,t) tiap frame untuk karakter yang berdiri,
    stride(r,t,frm,to,dur,face) untuk yang berjalan dari titik A ke B, point(r,i,t,at) buat nunjuk,
    nod(r,t) buat manggut, shiver(r,t) buat dingin atau nangis. Kaki dan tangan harus kelihatan
    bergerak di tiap shot yang ada karakternya. Dilarang: karakter meluncur tanpa langkah kaki.

URUTAN KERJA, ada checkpoint:
A. Tulis board.json: satu baris per shot isinya id, start, end, vo, location, set, size, move, action.
   Target 60-80 baris. Tunjukkan ke gue, tunggu oke.
B. Tulis episode.py: satu fungsi per shot, baris pertama fungsi manggil set builder,
   return fungsi animasi a(t). Karakter yang berdiri pakai walk(r,t), yang berjalan lintas frame pakai
   stride(r,t,frm,to,dur,face). Kamera di-set di dalam fungsi shot.
C. Render preview: SHOTS=<12-16 nomor> PW=540 CPU=1 SP=36 blender -b --python-exit-code 1 -P episode.py -- cek
   Pilih nomor yang nyakup SEMUA lokasi dan minimal 3 insert. Tile jadi satu sheet, LIHAT sheet-nya,
   bandingkan item per item sama references/style-guide.md, perbaiki yang gagal, baru kirim ke gue.
D. STOP, tunggu approval.
E. Setelah oke: python3 scripts/pack.py <folder project> out.zip, kirim zip-nya.

YANG GAGAL DAN JANGAN DIULANG:
- semua shot pakai city() yang sama, kamera cuma geser kiri-kanan
- 1 kalimat = 1 shot 6 detik, total 22 shot untuk 2 menit
- lokasi pindah tapi nyambung pakai pan
- deskripsi kosong, gak ada insert, gak ada wide establishing
- dua shot berurutan dengan ukuran dan move yang sama
- karakter digeser (nge-slide) dari kiri ke kanan tanpa kaki dan tangan bergerak
```

## English version

```
You are directing a Roblox-style 9:16 short with the roblox-story-shorts skill in this folder.
Read first, do not skip: SKILL.md, references/style-guide.md, references/video-deconstruction.md,
templates/example-board.json, examples/eraser/board.json, templates/blocks.py, scripts/engine.py.

EPISODE: <title>
SCRIPT: <path to naskah.txt or voice.mp3>
LENGTH: <2 min / 3 min>
STYLE: match the @nitestrs reference (480 s, 275 cuts) and the 68-shot eraser board.

HARD RULES, these are what make it look good:
1. RHYTHM. 1.5-2.5 s per shot, median about 1.6 s, never past 4 s. 2 minutes means 60-80 shots.
   Split each narration sentence into 1-3 shots. Never one sentence, one long shot.
2. LOCATIONS. At least 4 different locations per episode. Shoot each location from 2-4 angles:
   wide establishing, medium, close up, prop insert or over the shoulder. A location change is a
   hard cut (new shot function, new set, new camera), never a pan across.
3. INSERTS. Every 3rd or 4th shot is a prop insert (bowl, clipboard, book, TV, word box, clock,
   window) or a wide establishing shot.
4. VARIETY. No two neighbouring shots share a size. No two neighbouring shots share a camera move.
5. SETS. Use the existing builders: city, rumah_dalam, rumah_luar, kamar_tidur, dapur,
   halaman_sekolah, pasar, kandang, drumband, jalan_salju, papan_tulis, sup, papan, buku, tv, kuda,
   tree, bench, lamp, car. Need a location that is missing (forest, classroom, beach, church)?
   Write a new builder at the same detail level: textured materials, several layers, small details,
   its own camera.
6. WEATHER. Snow via snow(n) outside the shot function and snow_at(sp, t) inside a(t).
7. IN-WORLD TEXT. Signs, books, clipboards, chalkboards use text(). Never paint them.
8. CAMERA. cam()/look()/push(), lens 38-55, depth of field on, every shot sets its own camera.
9. CAPTIONS. 1-3 words per cue, lowercase, yellow or white fill with a black stroke, lower third,
   keep out of the bottom 320 px and the right edge.
10. LANGUAGE. Titles, captions and in-world text all in the requested language, consistently.
11. CHARACTER ANIMATION. A character that changes place WALKS with stride()/walk(), never slides by
    moving its location. After char(), call walk(r, t) every frame for a standing character,
    stride(r, t, frm, to, dur, face) to cross from A to B, point(r, i, t, at) to point, nod(r, t) to
    nod, shiver(r, t) for cold or crying. Legs and arms must visibly move in every shot that has a
    character. Forbidden: a character gliding with no leg or arm motion.

WORK ORDER, with checkpoints:
A. Write board.json: one row per shot with id, start, end, vo, location, set, size, move, action.
   Target 60-80 rows. Show it to me, wait for a yes.
B. Write episode.py: one function per shot, first line calls the set builder, returns the
   animation function a(t). The camera is set inside the shot function.
C. Render a preview: SHOTS=<12-16 numbers> PW=540 CPU=1 SP=36 blender -b --python-exit-code 1 -P episode.py -- cek
   Pick numbers that cover EVERY location and at least 3 inserts. Tile them into one sheet, LOOK at
   the sheet, check it item by item against references/style-guide.md, fix failures, then send it.
D. STOP and wait for approval.
E. After approval: python3 scripts/pack.py <project folder> out.zip and send the zip.

WHAT FAILED BEFORE, DO NOT REPEAT:
- every shot using the same city() set, camera only sliding left and right
- one sentence per shot at 6 s, 22 shots for 2 minutes
- changing location with a pan instead of a cut
- empty descriptions, no inserts, no wide establishing shots
- two neighbouring shots with the same size and move
- a character sliding across the frame with its legs and arms frozen
```

## Checklist before you say done

- [ ] board.json has 60-80 rows for 2 minutes, median 1.5 to 2.5 s, and every row has `location` and `set`
- [ ] at least 4 locations, each with 2-4 angles
- [ ] an insert or wide establishing shot every 3rd or 4th row
- [ ] no two neighbouring rows share `size` or `move`
- [ ] every shot with a character calls walk/stride so the legs and arms move, nobody slides
- [ ] every shot function calls its set builder on the first line
- [ ] preview sheet covers every location, and it was looked at against style-guide.md
- [ ] captions sit above the bottom 320 px, 1-3 words, one colour for the whole episode
