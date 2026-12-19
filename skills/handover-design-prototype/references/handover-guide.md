# Handover Guide — cara menurunkan isi dari URS + PRD

## A. Pemetaan sumber

| Section HANDOVER | Sumber |
|---|---|
| 1 Context Summary | URS problem + PRD §1 Executive Summary, §3 Objective, §4 target lagging |
| 2 Prototype Goal & Audience | Default: validasi detail flow end-to-end; reviewer PM + BO (BO dari header URS/PRD) |
| 3 Prototype Scope | PRD §6 Scope + §8 semua PR; konteks platform; titik sentuh lintas produk |
| 4 Screen Inventory | Diturunkan (§B) |
| 5 User Flows | Salin blok Mermaid PRD §7.x dan §9.1 apa adanya |
| 6 Business Rules for UI | PRD §9 + kebijakan dummy (§D) |
| 7 States & Edge Cases | PRD §11 + state dari AC/BR (§C) |
| 8 Demo Scenarios | PRD §12 Acceptance Criteria (§C) |
| 9 Open Questions for Design | PRD Lampiran A (item UI/UX) + gap (§E) |
| 3.1 Ruang gerak Design | Tabel zona 🟢/🔴 standar (selalu sama) + Scope Out dari PRD |
| 10 Change Log | Tabel kosong (atau dipertahankan saat revisi) |
| 11 Review Checklist | Template + daftar BR [TBD] |

## B. Menurunkan Screen Inventory

1. Telusuri setiap langkah user flow (PRD §7) dan setiap fitur (PRD §8).
2. Satu layar = satu tujuan utama user/aktor. Langkah berurutan dengan tujuan yang sama boleh digabung.
3. Kelompokkan per **konteks**: App user, Web, CMS/internal, dan **produk lain** (diberi label "Simulasi <Produk>").
4. Setiap SCR wajib punya minimal satu PR-ID. Cantumkan BR-ID yang memengaruhi tampilannya.
5. Fitur internal di PRD (pengaturan, laporan, monitoring) **wajib** punya layar CMS/internal.
6. Fitur yang PRD-nya menyebut "sistem melakukan X" tanpa menyebut di mana user/aktor melihat X → **jangan** membuat layar sendiri; jadikan gap (§E).

## C. States, Edge Cases & Demo Scenarios

**States** yang diprototype bila ada dasarnya di PRD:
- cabang di flowchart (ya/tidak),
- batas di BR (maksimal tercapai, saldo tidak cukup),
- kondisi di AC (Given ... then ...).

**Edge case PRD §11:**
- perlakuan sudah ditentukan → diprototype;
- perlakuan `[TBD]` → **tidak diprototype**, tetapi ditulis "Belum diputuskan" dan muncul di Panduan Demo.

**Demo Scenarios:**
- 1 DEMO per kelompok AC/flow yang membentuk cerita end-to-end; sertakan cabangnya.
- Setiap DEMO mencantumkan layar dan AC/PR/BR PRD yang divalidasi.
- Wajib ada DEMO untuk setiap konteks (user, internal, lintas produk) yang ada di scope.
- Bila ada fitur internal yang memengaruhi sisi user (misalnya pengaturan nilai), buat DEMO yang memperlihatkan efeknya di sisi user.

## D. Kebijakan dummy

Untuk nilai BR yang `[TBD]` di PRD:

| Situasi | Perlakuan |
|---|---|
| Nilai dibutuhkan agar demo berjalan (poin, batas, nilai tukar) | Beri **angka dummy bulat dan sederhana**, ditandai `*`, dengan catatan `*contoh, final [TBD] BR-xxx` |
| Nilai tidak dibutuhkan agar demo berjalan (masa berlaku, tanggal) | Tampilkan `[TBD]` tanpa angka |
| Definisi kualitatif `[TBD]` (syarat minimal) | Contoh sederhana yang ditandai `*` |

- Angka dummy **ditampilkan saat Review** dan boleh diubah PM.
- Angka dummy dipakai konsisten di semua layar dan demo.
- Angka dummy **tidak pernah** ditulis balik ke PRD.

## E. Deteksi gap

Gap = hal yang dibutuhkan agar prototype end-to-end berjalan, tetapi tidak didefinisikan PRD. Contoh pola:
- fitur sistem tanpa tempat tampil ("sistem menandai X" → di mana dilihat?);
- objek yang dimiliki user tanpa tempat melihatnya (voucher, riwayat, tiket);
- transisi antar-konteks tanpa langkah yang jelas;
- aktor internal yang disebut tetapi tidak punya fitur.

Untuk setiap gap tawarkan: **(a)** PM menjawab sekarang (masuk HANDOVER sebagai keputusan PM; sarankan juga PRD diperbarui), atau **(b)** jadikan Open Question for Design (default).
