# Story Slicing Guide

## 1. Flow → story fitur

**Aturan dasar:** satu story fitur = satu alur user yang menghasilkan nilai end-to-end, diambil dari PRD §7.1 User Journey (atau HANDOVER §5 / HANDBACK §2 bila lebih rinci).

Langkah:
1. Daftar semua flow di PRD §7.1 (dan flow baru dari Design Findings yang disetujui).
2. Untuk setiap flow, kumpulkan PR (§8), BR (§9), Edge Case (§11), AC (§12), dan layar SCR yang dilaluinya.
3. Terapkan aturan pecah/gabung:

| Kondisi | Tindakan |
|---|---|
| Flow berisi ≥ 2 cabang besar yang masing-masing bisa dirilis dan diuji terpisah (misalnya "tukar voucher" dan "tukar merchandise") | Pecah menjadi 2 story |
| Flow terlalu besar untuk satu sprint menurut perkiraan wajar (banyak layar + integrasi baru) | Pecah per tahap yang tetap bernilai (misalnya "lihat katalog" dan "proses penukaran") dan catat di Open Questions untuk dikonfirmasi saat grooming |
| Layar kecil yang hanya bagian dari satu flow (modal konfirmasi, toast, empty state) | Gabung ke story flow tersebut |
| Fitur lintas flow (notifikasi, pengaturan, onboarding) | Story tersendiri bila punya PR sendiri |
| CMS / admin untuk mengelola konten flow | Story tersendiri, `[CMS] <nama>` |
| Kebutuhan non-fungsional di PRD (performa, keamanan, consent) | Masuk AC story terkait; story tersendiri hanya bila PRD mendefinisikannya sebagai pekerjaan terpisah |

4. Setiap PR **Must/Should** di fase rilis yang di-breakdown harus menjadi bagian dari tepat **satu story utama** (boleh disebut di story lain sebagai referensi). PR di luar fase → `Deferred`.

## 2. Subtask per story fitur

| Subtask | Kode ID | Dibuat bila | Isi |
|---|---|---|---|
| `[BE]` Backend | `-BE` | Ada data baru, perubahan data, logika bisnis/validasi BR di server, integrasi sistem lain (PRD §7.2, §14) | Kebutuhan data & logika per BR, integrasi, validasi, error handling, logging. Tanpa desain API kecuali tertulis di PRD |
| `[FE Web]` Frontend Web | `-FEW` | Platform rilis mencakup Web (termasuk CMS bila dikerjakan tim FE Web) | Layar (SCR) yang dibangun, interaksi utama, states, integrasi ke BE, event tracking |
| `[FE App]` Frontend App | `-FEA` | Platform rilis mencakup App | Sama seperti FE Web, untuk App |
| `[QA]` QA | `-QA` | **Selalu** di story fitur | Skenario uji dari AC (positif, negatif, batas), platform yang diuji, regresi terkait, verifikasi tracking |

Aturan tambahan:
- Kalau pekerjaan satu role terlalu besar, pecah menjadi beberapa subtask dengan nomor urut (`-BE1`, `-BE2`) dan judul yang jelas.
- Story tanpa perubahan server (misalnya hanya ubah tampilan memakai data yang sudah ada) → **tanpa** subtask BE; tulis alasannya di Notes story.
- Pekerjaan yang dipakai banyak story (misalnya API saldo poin) ditaruh di story **pertama** yang membutuhkannya; story lain mencantumkan dependensi `Depends on: ST-xx`.

## 3. Rincian subtask

**BE**
- Kebutuhan data dan aturan: sebutkan BR-ID dan nilainya (atau `[TBD]` bila belum final).
- Integrasi / sistem terkait dari PRD §7.2 dan §14.
- Error case yang harus ditangani (dari Edge Cases §11 dan HANDBACK States).
- Checklist DoD BE (lihat `writing-rules.md` §5).

**FE Web / FE App**
- Layar: daftar SCR-ID + nama layar final dari HANDBACK §2 (bukan dari HANDOVER bila sudah ada HANDBACK).
- Interaksi utama: rujuk ELM-ID dari HANDBACK §3 (cukup yang utama, tidak perlu menyalin semua).
- States: sukses, gagal, kosong, batas, loading (HANDBACK §4).
- Link prototype dan desain.
- Tracking: daftar event dari tracking plan untuk layar ini (`EV-xx event_name`). Kalau tracking plan belum ada → `[TBD: tracking plan]`.
- Nilai dummy dari prototype **tidak** dipakai sebagai nilai final; rujuk BR.

**QA**
- Skenario uji diturunkan dari setiap AC story (minimal 1 skenario per AC) + state gagal/batas.
- Platform & device yang diuji (Web browser, App OS) sesuai platform rilis.
- Regresi area terkait yang disebut di PRD.
- Verifikasi tracking (GTM Preview / DebugView) bila ada tracking plan.

## 4. Story QA tersendiri (opsional)

Bila ada ≥ 2 story fitur, tawarkan satu story `[QA] End-to-end & regression` dengan subtask: E2E lintas flow, regresi, UAT support, dan verifikasi tracking keseluruhan. Buat hanya bila PM menyetujui saat review.

## 5. Dependensi

Tulis di field `Depends on` story:
- antar story (`ST-03` butuh data dari `ST-02`)
- eksternal dari PRD §14 (tim/sistem lain, vendor, legal)
- keputusan yang belum final (`[TBD] BR-004`) → juga masuk Open Questions
