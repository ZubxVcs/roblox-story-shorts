# FIX PROMPTS: Pajak Ingatan, revisi preview 1-3

STATUS: s38 (nama jadi OREN) dan s30 (rambut jadi bob pendek) SUDAH dikerjakan langsung di gambar, lihat pajak-ingatan-preview-v2.zip. Yang masih perlu regen cuma s10 (dua telur jadi dua mangkuk bubur) plus shot dobel yang angle-nya sama.

Dipakai kalau preview dari cloud udah jadi dan ada yang salah. Jangan regenerate semua, cuma shot yang disebut. Paste bagian "Prompt patch" ke chat yang sama.

## 0. Yang dicek dari priveu.zip

Masalah yang kelihatan di preview:

- s10 (preview 1): keluar dua telur ceplok numpuk, harusnya dua mangkuk bubur (ayah masak buat dua orang)
- s30 (preview 2): rambut ibu dari belakang gumpal kaya sanggul gede nutup tengkuk, aneh
- s38 (preview 2): kertasnya nulis "KARL", nama asli, harusnya nama fiksi
- s09 dan s15 (preview 1): ada objek putih lonjong kaya telur, padsahal mangkuk atau cincin
- s20 (preview 1): relief tangan di dinding, artefak, ganti jadi ukiran biasa
- komposisi dobel: s01=s19, s08=s12, s11=s18=s22=s23, s29=s43, s34=s46, s55=s58, s57=s62
- karakter gonta-ganti: ibu di s25/s30/s38 beda wajah sama s49/s65, anak di s06 beda sama s50

## 1. Nama fiksi (ganti KARL)

Nama anak: *OREN*. Nama ibu: *MARA*. Jangan pakai nama asli siapa pun, jangan pakai KARL atau Karel.

Blok nama yang dipakai di semua shot yang ada kertas atau papan:

```
a cream paper notice with a red wax seal, bold clear lettering reading exactly
"PAJAK MUSIM DINGIN" on the first line and "NAMA: OREN" on the second line,
all caps, black ink, no other text, spelling exactly OREN
```

Kalau generator masih ngaco nulis nama, ganti jadi tanpa teks nama:

```
a cream paper notice with a red wax seal and two lines of black ink marks,
no readable words, softened and out of focus
```

## 2. Rambut ibu (dari belakang)

Masalah: gumpalan bulat gede di belakang kepala nutup tengkuk. Versi bener buat cewek muda R6 dari belakang: rambut rata mengikuti kepala, satu kuncir atau kepang turun di tengah punggung, tengkuk kelihatan.

Blok rambut (salin persis, dipakai di s30, s41, s43, s46 dan tiap shot ibu dari belakang):

```
ROBLOX R6 female avatar, blocky six part body, smooth blocky hair cap that follows the skull shape,
dark brown hair, one low ponytail hanging straight down the centre of the back to mid back,
thin blocky ponytail no wider than the neck, hairline smooth on top and sides, ears half covered,
back of the neck clearly visible, flat hair silhouette, NO bun, NO high ponytail, NO big hair mass
```

Kalau masih aneh, ganti ke versi paling aman: rambut pendek sebahu.

```
short dark brown bob, smooth blocky hair cap ending at the jawline, neck visible, no ponytail, no bun
```

## 3. Prompt patch siap paste

```
Revisi cuma 6 shot ini, jangan regenerate yang lain. Ganti nama anak jadi OREN, nama ibu jadi MARA,
jangan ada nama asli di kertas mana pun.

s10: dua mangkuk bubur ditaruh BERDAMPINGAN di atas meja kayu, satu sendok kayu di tiap mangkuk,
uap tipis naik, dilihat dari sudut atas 45 derajat. Jangan numpuk, jangan ada telur.
Isinya bubur gandum putih kental dengan sedikit madu, bukan telur ceplok.
Roblox style 3D render, 9:16, high angle close up, static, cold morning light through the window.
negative: fried egg, sunny side up, egg yolk, stacked bowls, one bowl on top of another, plates, text.

s30: ibu jalan dari belakang di jalan salju malam, mantel abu, kuncir satu turun di tengah punggung.
Pakai blok rambut baru: rambut rata mengikuti kepala, kuncir kecil lurus, tengkuk kelihatan,
tanpa sanggul, tanpa gumpalan bulat di belakang kepala.
Roblox style 3D render, 9:16, medium shot from behind, slow pan, snow falling, moonlight on the coat.
negative: bun, chignon, giant hair ball, hair covering neck, hair floating.

s38: kertas pajak di tangan anak, tulisan jelas "PAJAK MUSIM DINGIN" baris pertama,
"NAMA: OREN" baris kedua, cap lilin merah, huruf hitam, gak ada tulisan lain.
Roblox style 3D render, 9:16, insert close up, slight push in.
negative: KARL, Karel, other names, blurred letters, extra lines of text.

s09: ayah memegang satu mangkuk bubur hangat dua tangan, bukan telur.
s15: cincin kawin emas di dalam kotak kayu terbuka, bukan objek putih lonjong.
s20: ukiran batu biasa di atas pintu menara, bentuk tangan simpel satu warna batu, tanpa relief aneh.

Buat yang dobel, kasih angle beda biar gak sama:
s19: sudut dari atas tower, bukan jalan yang sama dengan s01
s12: reverse angle dari seberang meja, bukan s08
s43: dari dalam menara, bukan s29
s46: dari samping pintu, bukan s34
s58: dari pintu dapur, bukan s55
s62: extreme close up mangkuk tanpa tangan, bukan s57
```

## 4. Blok yang bikin preview gak gampang dobel

Tiap prompt shot wajib beda di tiga hal ini, bukan cuma beda objek:

- posisi kamera: tulis sudut dan tingginya ("low angle from the left, camera at knee height", "high angle from the roof")
- arah hadap karakter ("facing left", "facing camera, four metres away", "seen from behind at the right third")
- waktu dan cuaca ("dusk, snow starting", "deep night, no wind", "grey morning, snow on the sill")

Kalau tiga ini sama, generator bakal ngulang gambar yang sama walau deskripsinya beda.
