# Discovery Guide: Core Must-Know + Dynamic Topic Pack

Discovery **tidak** dijalankan section per section. Gunakan daftar ini sebagai peta kebutuhan informasi, lalu ajukan pertanyaan yang paling relevan dengan percakapan. Satu pertanyaan yang baik bisa mengisi beberapa item.

## A. Core Must-Know (wajib, semua topik)

| # | Item | Mengisi section URS | Contoh pertanyaan natural |
|---|---|---|---|
| C1 | **Problem**: apa masalahnya, siapa yang mengalami, apa dampaknya ke user dan bisnis | Background, Problem Statement | "Apa yang terjadi hari ini yang membuat ini perlu dikerjakan? Siapa yang paling dirugikan?" |
| C2 | **Target user / segmen** | User Groups | "Kalau harus memilih satu kelompok user yang paling penting untuk inisiatif ini, siapa?" |
| C3 | **Evidence & baseline**: data, angka, keluhan, atau observasi | AS-IS, Objective (baseline) | "Dari mana kita tahu masalah ini nyata? Ada angka saat ini?" |
| C4 | **Objective + target terukur** | Business Objective, Expected Outcome | "Kalau berhasil, angka apa yang berubah, dari berapa ke berapa, dalam berapa lama?" |
| C5 | **Business Owner** (approver) | Header, Approval | "Siapa yang akan menyetujui kebutuhan ini secara bisnis?" |
| C6 | **Constraint utama**: deadline, budget, regulasi, dependency | Constraints & Dependencies | "Ada batas waktu, budget, atau ketergantungan ke tim/sistem lain?" |

`[TBD]` boleh untuk C3/C4/C6, asalkan ada PIC yang akan melengkapinya. C1, C2, dan C5 tidak boleh `[TBD]`.

## B. Topic Pack (dinamis)

Klasifikasikan inisiatif berdasarkan sinyal. Satu inisiatif boleh masuk lebih dari satu pack. Gunakan hanya item yang relevan. Prioritas: ★ = tanyakan bila belum terjawab, ☆ = tanyakan bila waktu memungkinkan.

### TP1: Engagement / Retention / Growth
**Sinyal:** user tidak aktif, retensi, MAU/DAU, gamification, loyalty, reminder, community, konten.

| Item | Prioritas | Fokus |
|---|---|---|
| Definisi "aktif" yang bernilai (aktivitas spesifik, bukan sekadar membuka aplikasi) | ★ | Hindari vanity metric |
| Titik drop-off / funnel saat ini | ★ | Di mana user hilang |
| Perilaku/habit yang diinginkan (frekuensi ideal) | ★ | TO-BE dari sisi user |
| Fitur yang saat ini sudah mendorong engagement | ☆ | AS-IS |
| Value exchange: user dapat apa, bisnis dapat apa | ★ | Lensa value |
| Reward/insentif: ada atau tidak, budget, keterkaitan dengan program loyalty yang ada | ☆ | Bila ada reward |

### TP2: Transaction / Monetization
**Sinyal:** voucher, pricing, promo, checkout, payment, poin bernilai uang, redeem.

| Item | Prioritas | Fokus |
|---|---|---|
| Aturan bisnis utama (siapa berhak, berapa, kapan, batasan) | ★ | Calon BR di PRD |
| Dampak ke revenue / margin / cost | ★ | Unit economics |
| Risiko fraud/abuse dan kontrol yang dibutuhkan bisnis | ★ | |
| Kebutuhan rekonsiliasi / laporan finansial | ☆ | Finance stakeholder |
| Edge case bisnis (refund, cancel, expired) | ☆ | |

### TP3: Internal Process / Operational (umumnya produk internal)
**Sinyal:** approval, laporan, manual Excel, proses internal, SOP, efisiensi.

| Item | Prioritas | Fokus |
|---|---|---|
| Alur proses AS-IS (langkah, aktor, tools) | ★ | |
| Volume dan waktu proses saat ini | ★ | Baseline efisiensi |
| Titik bottleneck / error terbesar | ★ | |
| SOP / kebijakan yang mengatur proses (jika user menyebutkan) | ☆ | Jangan diasumsikan |
| Output yang dibutuhkan (keputusan / laporan apa) | ☆ | |

### TP4: Partner / Incentive (umumnya produk partner)
**Sinyal:** program agen/referral, POS, event, partner redeem, insentif, target partner.

| Item | Prioritas | Fokus |
|---|---|---|
| Siapa partner dan perannya | ★ | |
| Skema insentif / perhitungan (level kebutuhan) | ★ | SRS trigger |
| Proses dispute / koreksi | ☆ | |
| Kontrol dan audit yang dibutuhkan bisnis | ☆ | |

### TP5: Integration / Data
**Sinyal:** CDP, customer data platform, third-party, sinkronisasi, single customer view, tracking.

| Item | Prioritas | Fokus |
|---|---|---|
| Sistem/produk yang terlibat dan pemilik datanya | ★ | Dependency |
| Kebutuhan bisnis atas data (keputusan apa yang dibantu) | ★ | Hindari integrasi tanpa tujuan |
| Data personal/sensitif yang terlibat dan consent | ★ | SRS trigger |
| Frekuensi kebutuhan data (harian, real-time, dsb.) dalam ukuran nyata | ☆ | Hindari "real-time" yang kabur |

### TP0: Perubahan kecil
**Sinyal:** ganti wording, tambah field, minor UI, bug kecil.
→ Sampaikan bahwa ini kandidat **Tier 1 (Jira-first)** dan URS kemungkinan tidak diperlukan. Lanjutkan hanya bila user tetap meminta.

## C. SRS Trigger (selalu dicatat bila muncul)

Point, pricing, voucher, atau payment calculation · transaksi finansial · cross-system / third-party integration · perubahan data signifikan · data personal/kesehatan · security & access control · logika bisnis kompleks · audit/compliance.

## D. Readiness

- **Readiness** = (Core terisi + item ★ Topic Pack terisi) / (6 + jumlah item ★ yang relevan). `[TBD]` dengan PIC dihitung setengah.
- CTA Phase 2 muncul bila C1–C6 terisi dan ≥ 70% item ★ terisi, atau bila user meminta.

## E. Teknik efisiensi

- Mulai dengan pertanyaan terbuka ("ceritakan..."), lalu tajamkan.
- Gabungkan pertanyaan yang berkaitan: "Angka MAU saat ini berapa, dan target realistisnya berapa dalam 6 bulan?"
- Beri contoh jawaban untuk pertanyaan abstrak.
- Jangan menanyakan sesuatu yang bisa langsung dikonfirmasi dari materi user. Cukup tampilkan dan minta koreksi.
