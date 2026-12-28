# Prompt buat Claude (cloud): revisi preview Pajak Ingatan

Paste blok di bawah ini ke Claude yang pegang skill `roblox-story-shorts-cloud`, sambil lampirkan tiga sheet preview (preview_1.png, preview_2.png, preview_3.png dari priveu.zip). Jangan paste gambar hasil edit gue, biar Claude lihat versi aslinya dan ngerti masalahnya.

---

```
Gue kasih 3 contact sheet preview episode "Pajak Ingatan" (61 shot, 2 menit).
Sheet 1 = s01-s24, sheet 2 = s25-s48, sheet 3 = s49-s65. Grid 6 kolom, label kuning di kiri atas tiap panel.

Tugas lu: TULIS ULANG PROMPT GAMBAR cuma buat shot yang gue sebut di bawah. Jangan regenerate
semua, jangan ubah shot lain, jangan bikin cerita baru. Ikut aturan di skill roblox-story-shorts-cloud
yang gue paste, terus keluarin prompt 9:16 siap tempel ke generator gambar.

Yang salah di preview sekarang:

1. NAMA. Shot s38 kertasnya nulis "KARL". Itu nama asli, dilarang. Ganti jadi nama fiksi: anak = OREN,
   ibu = MARA. Semua kertas, papan, atau tulisan di dunia yang nyebut nama anak wajib OREN.
   Format teks di kertas: baris pertama "PAJAK MUSIM DINGIN", baris kedua "NAMA: OREN", cap lilin merah.

2. RAMBUT IBU DARI BELAKANG (s30). Sekarang rambutnya gumpalan bulat gede kaya sanggul, nutup tengkuk,
   aneh buat cewek muda. Ganti jadi rambut pendek sebahu (bob) rata ngikut kepala, ujungnya di garis rahang,
   tengkuk kelihatan, gak ada sanggul, gak ada gumpalan, gak ada kuncir tebal.
   Blok rambut yang dipakai persis di semua shot ibu:
   "ROBLOX R6 female avatar, short dark brown bob, smooth blocky hair cap that follows the skull shape,
   ends at the jawline, no ponytail, no bun, no hair mass, back of the neck clearly visible, flat hair silhouette"

3. TELUR DOBEL (s10). Shot ini harusnya dua mangkuk bubur berdampingan di meja kayu (ayah masak buat dua
   orang), keluar dua telur ceplok numpuk. Tulis ulang: dua mangkuk bubur gandum putih kental, satu sendok
   kayu tiap mangkuk, uap tipis, dilihat dari atas 45 derajat, BERDAMPINGAN bukan numpuk.
   Negative: fried egg, egg yolk, sunny side up, stacked bowls, plates.

4. OBJEK ANEH. s09 harusnya ayah megang mangkuk bubur, keluar objek putih lonjong. s15 harusnya cincin kawin
   di kotak kayu, keluar objek putih lonjong di atas cincin. s20 harusnya ukiran batu biasa di atas pintu
   menara, keluar relief tangan aneh. Tulis ulang ketiganya.

5. SHOT DOBEL (angle sama, harus dibedain). Tulis ulang yang kanan ini biar sudutnya beda:
   s19 beda dari s01 (dari atas tower), s12 beda dari s08 (reverse angle seberang meja),
   s43 beda dari s29 (dari dalam menara), s46 beda dari s34 (dari samping pintu),
   s58 beda dari s55 (dari pintu dapur), s62 beda dari s57 (extreme close up mangkuk tanpa tangan).

ATURAN TIAP PROMPT:
- 9:16 vertikal, Roblox style 3D render, gambar bergaya blocky R6, grain halus.
- Blok karakter dan blok lokasi disalin PERSIS sama di tiap prompt (nama blok gak boleh beda-beda).
- Tiap prompt wajib beda di tiga hal dari shot sebelumnya: sudut + tinggi kamera, arah hadap karakter,
  waktu dan cuaca. Kalau tiga ini sama, generator ngulang gambar yang sama.
- Satu aksi per shot. Jangan ada teks caption atau UI di dalam gambar.
- Kalau shot ada nama di kertas, tulis ejaan persis: OREN.
- Jangan pernah pakai nama KARL, Karel, atau nama orang nyata lain.

FORMAT JAWABAN (cuma ini, jangan basa-basi):
satu blok kode per shot, urut id, isinya:
shot id, lalu 4-8 baris prompt gambar, lalu satu baris "negative: ...".
Urutan yang gue mau: s09, s10, s12, s15, s19, s20, s30, s38, s43, s46, s58, s62.
```

---

## Kalau Claude males baca sheet-nya

Tambahkan satu baris ini di bawah blok:

```
Sheet-nya udah gue cek, masalahnya persis yang gue sebut di atas. Gak perlu ngoreksi lagi, langsung tulis prompt revisinya.
```

## Sesudah Claude jawab

Ambil 12 blok prompt itu, tempel satu-satu ke generator gambar yang sama dengan yang gue pakai sebelumnya,
terus susun ulang sheet-nya. Panel yang lain jangan diubah.
