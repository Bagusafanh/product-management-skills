# PRD Discovery Guide

## A. Intake URS

| Kondisi URS | Perlakuan |
|---|---|
| Dibuat oleh skill `urs-writer-docs` | Baca langsung: header, problem, objective, UR table, open items, Lampiran A (requested solution), Lampiran B (tier/SRS) |
| Format lain (.docx/.pdf/.md/email) | Ekstrak ke struktur: problem, objective, target user, requirement. Kalau tidak ada UR-ID, beri **ID sementara** (UR-001, dst.) dan minta konfirmasi |
| URS tipis (tanpa problem / objective / target user / BO) | Tanyakan yang hilang saja, **maksimal 1 putaran**, lalu lanjut |
| Tidak ada URS sama sekali | Sarankan memakai `urs-writer-docs` dulu. Kalau user menolak, jalankan 1 putaran Core (problem, user, objective, BO) |

Catat di header PRD: `Related Documents: <URS Document ID> <versi> (<status>)`.

## B. Pertanyaan per fase (pola, sesuaikan dengan konteks)

### ② Solution Frame
- Dari requested solution di URS, mekanisme **inti** mana yang paling menjawab akar masalah? (pecah solusi besar menjadi mekanisme konkret)
- Dasar pemilihan: data, insight user, benchmark, atau arahan bisnis?
- Value untuk user apa? Value untuk bisnis apa?
- Alternatif apa yang dipertimbangkan / ditolak, dan kenapa?

### ③ Scope & MVP
- Dari kandidat fitur (usulan), mana yang masuk, diubah, atau dihapus?
- Mana yang MVP dan mana fase berikutnya? Apa yang jelas **tidak** termasuk?
- Deadline dan dependency apa yang membatasi MVP?
- Apakah prioritas UR berubah setelah diskusi solusi?

### ⑤ Measure & Release
- Metrik leading apa yang menunjukkan fitur bekerja sebelum metrik lagging bergerak?
- Guardrail apa yang tidak boleh memburuk (biaya, komplain, performa fitur lain)?
- Rilis langsung penuh, pilot, A/B, atau bertahap? Kriteria go/no-go?
- Siapa yang menyiapkan CS, konten, dan monitoring setelah rilis?

## C. Feature Loop (per fitur)

| Langkah | Pertanyaan pola |
|---|---|
| User flow | Dari mana user masuk ke fitur ini? Langkahnya apa saja sampai selesai? |
| Business rules | Siapa yang eligible? Berapa nilainya? Batas maksimal/minimal? Kapan berlaku/kedaluwarsa? Apa yang terjadi bila dibatalkan? |
| Edge cases | Kalau gagal / dibatalkan / data berubah / status user berubah, apa yang terjadi? |
| Abuse | Bagaimana user bisa curang? Apa yang dianggap tidak wajar? |
| Acceptance | Bagaimana bisnis tahu fitur ini bekerja benar? |

Angka business rules yang belum diputuskan → `[TBD]` + PIC (biasanya BO/Finance). **Jangan menyarankan angka.**

## D. Sinyal & Conditional section

| Sinyal | Dampak |
|---|---|
| Poin/voucher/payment/harga/transaksi finansial | SRS trigger; Edge Cases wajib; guardrail biaya wajib; Finance sebagai stakeholder |
| Integrasi lintas produk/sistem/third-party | SRS trigger; Cross-system Flow diagram; Dependencies wajib |
| Data personal/kesehatan | SRS trigger; consent & edge case pencabutan consent |
| Status/siklus (streak, order, approval) | State diagram |
| Tier 2–3 | Tracking & Analytics wajib |

## E. Refinement Question Pack

Kumpulkan sepanjang discovery:

| # | Pertanyaan | Untuk (UI/UX / Eng/SA / Tech Lead / Data / Legal) | Terkait (PR/BR) |

Masuk Refinement Pack bila jawabannya butuh keahlian teknis/desain/legal, atau PM menjawab "tidak tahu, tanya tim X".
