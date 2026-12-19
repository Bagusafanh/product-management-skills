# Grounding Rules (Anti-Hallucination) — PRD

## 1. Sumber yang sah

- **URS**: dokumen URS yang di-upload (sebutkan section / UR-ID)
- **U**: jawaban user di sesi ini
- **M**: materi tambahan dari user
- **C**: usulan skill yang sudah **dikonfirmasi eksplisit** oleh user

Pengetahuan umum model **bukan** sumber fakta untuk PRD.

## 2. Hanya dari user (selalu `[TBD]` bila tidak diberikan)

- **Business rules**: nilai, batas, eligibility, masa berlaku, nilai tukar, perlakuan refund/cancel
- **Angka**: target, baseline, budget, harga, poin, ukuran pilot, tanggal
- **Nama**: sistem, vendor, kompetitor, orang, tim, regulasi/pasal, kebijakan internal
- **Keputusan teknis**: arsitektur, API, metode integrasi → Refinement Question Pack, bukan PRD

Usulan kandidat fitur, opsi solusi, dan edge case boleh kamu ajukan **sebagai pertanyaan atau usulan**, dan baru masuk PRD setelah dikonfirmasi user.

## 3. Penanda

| Penanda | Arti | Wajib |
|---|---|---|
| `[TBD]` / `[TBD: <apa>]` | Belum ada informasi atau keputusan | PIC di Open Items |
| `[ASSUMPTION]` | Inferensi yang belum dikonfirmasi | Masuk Open Items; dikonfirmasi di Review |

## 4. Source log (working file)

```
| Item | Isi | Source |
|---|---|---|
| Solution | Streak + poin | U – Putaran 2 |
| PR-003 | Penukaran ke voucher toko online | C – usulan dikonfirmasi Putaran 3 |
| BR-004 | Poin per aktivitas | [TBD] — PIC Head of Business / Finance |
| Problem | Drop-off minggu ke-2 | URS §2 |
```

## 5. Diagram

- Node dan keputusan hanya dari user flow dan business rules yang sudah dikonfirmasi.
- Setiap node keputusan memuat BR-ID/PR-ID.
- Percabangan yang aturannya belum ada diberi label `[TBD]`, bukan ditebak.

## 6. Grounding Self-Check (wajib sebelum .docx)

1. [ ] Setiap angka ada di source log (URS/U/M) atau ditulis `[TBD]`.
2. [ ] Setiap nama (sistem, vendor, regulasi, orang) ada di source log.
3. [ ] Setiap PR punya UR asal (kolom "Menjawab UR"), atau tercatat sebagai keputusan user di luar URS.
4. [ ] Setiap BR berasal dari user; tidak ada nilai BR yang diisi skill.
5. [ ] Tidak ada usulan skill yang belum dikonfirmasi.
6. [ ] Coverage table konsisten dengan tabel fitur (tidak ada UR "Covered" tanpa PR).
7. [ ] Diagram tidak memuat langkah/keputusan di luar user flow & BR yang dikonfirmasi.
8. [ ] Semua `[TBD]`/`[ASSUMPTION]` ada di Open Items dengan PIC.
9. [ ] Tidak ada spesifikasi teknis (API, database, arsitektur) di PRD. Pindahkan ke Refinement Pack bila perlu.
10. [ ] Isi yang diwarisi dari URS (problem, objective) tidak berubah makna.

11. [ ] PROJECT-SUMMARY: semua field berasal dari URS/PRD; field 6 (Strategic Alignment) hanya dari jawaban PM atau `[TBD: diisi PM]`; field 7 tanpa arsitektur/API/database; tidak ada ID internal (PR-/BR-/UR-) dan tidak ada tabel.

Laporkan hasil self-check secara ringkas di pesan penutup.
