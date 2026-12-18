# BRIEF Ep.NN <Judul> — untuk <model builder>

## Tugas
Buat komposisi Remotion `<Name><NN>` di `remotion-shorts/src/videos/diorama/<Name><NN>.tsx`, daftar di `src/index.tsx`.
1080×1920, 30 fps, durasi = `timeline.json` → `frames`.

## Input (jangan diubah)
- Audio master: `mix.mp3`. Putar sekali, jangan tambah suara/musik lagi.
- `timeline.json`: start/end tiap shot (detik + frame).
- `subs.srt`: subtitle (label pembicara dalam [kurung]).
- Naskah: `storyboard/<file>.md` (tabel shot = sumber kebenaran).
- Casting: `casting.md` (outfit tiap tokoh, lokasi + sumber library) dan `cast.json`.

## Aturan visual (wajib)
- Dunia realistis (laut GLSL, kabut, asap, cahaya perang), karakter kartun 2D paper-cut.
- Tidak ada bagian yang terpotong (tangan, senapan, helm, roda). Properti panjang = objek 3D.
- Tidak ada karakter diam total. Kamera di-ease, tanpa hard cut dalam satu tempat.
- Safe zone Shorts: atas 8 %, kanan 16 %, bawah 25 %, kiri 4 %.
- Pakai ulang: zimSea.ts, zimNavy.ts, Doolittle11.tsx, brestLook.ts, sarTex.ts, sarProps.ts.
- Model sesuai era (sebutkan: <kapal/pesawat/kostum>).

## Standar kualitas
- Patokan: Britain27.tsx + BloodyApril.tsx (resep di skill clip-studio `references/world-quality.md`).
- Lolos `flicker_scan.py` dan skor ≥ 8/10 per shot sebelum render.
- Subtitle di tengah 68–74 % tinggi layar.

## Titik cek (detik)
- <44,0 tembakan> · <73,0 jatuh> · <...>

## Serahkan
- Lembar preview 50 still (`scripts/cs/stills.mjs` + `contact_sheet.py`), bukan render penuh.
- Laporan ≤ 5 baris + perintah render untuk Renderer.
