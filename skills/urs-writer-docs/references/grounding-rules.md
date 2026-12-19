# Grounding Rules (Anti-Hallucination)

Tujuan: setiap kalimat di URS bisa dipertanggungjawabkan di depan Business Owner dan auditor.

## 1. Sumber yang sah

Isi URS hanya boleh berasal dari:
- **U**: jawaban user di sesi ini
- **M**: materi yang diberikan user (notes, transcript, dokumen, data), dengan nama file/bagiannya
- **C**: usulan skill yang sudah **dikonfirmasi eksplisit** oleh user di sesi ini

Pengetahuan umum model **bukan** sumber yang sah untuk fakta di URS.

## 2. Dilarang dikarang (selalu `[TBD]` bila tidak diberikan user)

- Angka: baseline, target, volume, budget, persentase, tanggal, jumlah user
- Nama: kompetitor, orang, tim, vendor, sistem, produk di luar yang disebutkan user
- Regulasi, undang-undang, pasal, standar, atau kebijakan internal organisasi
- Data pasar, benchmark industri, rata-rata konversi, atau klaim "biasanya..."
- Kutipan atau pernyataan yang diatribusikan ke stakeholder

Boleh: menulis kebutuhan generik **tanpa** menyebut sumber spesifik. Contoh: "sesuai ketentuan privasi data yang berlaku. [TBD: konfirmasi Legal]".

## 3. Penanda

| Penanda | Arti | Wajib ada |
|---|---|---|
| `[TBD]` | Informasi belum tersedia | PIC di Open Items |
| `[TBD: <apa>]` | Spesifik apa yang kurang | PIC di Open Items |
| `[ASSUMPTION]` | Inferensi skill yang belum dikonfirmasi | Masuk Open Items, dikonfirmasi saat Review |

Jangan pernah "menghaluskan" `[TBD]` menjadi kalimat yang terdengar pasti.

## 4. Source log (di working file)

Setiap putaran, catat di `product-docs/_working/<slug>-discovery.md`:

```
| Item | Isi | Source |
|---|---|---|
| C3 Baseline | MAU stagnan, new user naik | U – Putaran 2 |
| C4 Target | [TBD] | — (PIC: Data Analyst) |
| UR-005 | Consent data kesehatan | C – dikonfirmasi user di Review |
```

## 5. Kolom Source di tabel User Requirements

Setiap UR memiliki Source: `Discovery` (U/M) atau `Usulan – dikonfirmasi` (C). UR usulan yang ditolak atau belum dikonfirmasi **tidak** dimasukkan.

## 6. Grounding Self-Check (wajib sebelum .docx dibuat)

Baca ulang file .md hasil generate dan cek:

1. [ ] Setiap **angka** muncul di source log atau ditandai `[TBD]`.
2. [ ] Setiap **nama** (orang, kompetitor, sistem, regulasi) muncul di source log.
3. [ ] Setiap **UR** punya Source yang valid; tidak ada UR usulan yang belum dikonfirmasi.
4. [ ] Tidak ada kalimat "biasanya", "umumnya industri", atau "berdasarkan best practice" yang menyiratkan fakta tanpa sumber.
5. [ ] Semua `[TBD]` dan `[ASSUMPTION]` tercantum di Section Open Items dengan PIC.
6. [ ] Tidak ada solusi teknis (UI, API, database, teknologi) di section 1–8. Kalau ada, pindahkan ke Lampiran A.
7. [ ] Problem statement dan objective konsisten dengan yang dikonfirmasi user di Review.

Kalau ada temuan, perbaiki file .md dulu, lalu laporkan ringkas hasil self-check di pesan penutup.
