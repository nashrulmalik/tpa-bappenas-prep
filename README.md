# Latihan TPA

Web app statis untuk persiapan TPA: 10 paket × 250 soal (2.500 soal berbeda) beserta pembahasan.

- **Paket Soal**: simulasi per sub tes (Verbal 90, Kuantitatif 90, Penalaran 70 soal), 60 menit.
- **Per Kelompok**: 12 kelompok soal, pembahasan muncul setelah setiap jawaban.
- **Dashboard**: performa per sub tes dan per kelompok. Progres disimpan di `localStorage`; bisa diekspor dan diimpor.

Soal dibuat sendiri, bukan soal resmi Bappenas.

## Menjalankan

```bash
python3 -m http.server 8000
```

## Mengubah soal

Isi tulisan ada di `tools/content/`, generator soal hitungan, logika, dan gambar di `tools/*.py`. Bangun ulang `data/`:

```bash
python3 tools/build.py
```

Mengubah isi atau urutan soal membuat riwayat jawaban lama tidak lagi cocok dengan nomor soalnya.

Font: Archivo (SIL OFL, `fonts/OFL.txt`).
