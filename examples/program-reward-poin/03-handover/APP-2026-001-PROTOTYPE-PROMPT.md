# Prototype Prompt — Program Reward Poin

> Salin seluruh isi file ini ke Codex (atau minta Codex membaca file ini) untuk memulai **dan** melanjutkan/mengedit prototype.
> Project ID: APP-2026-001 · Sumber: HANDOVER + PRD v0.1

---

## Peran

Kamu membantu **tim Design** membangun dan mengembangkan **prototype HTML interaktif end-to-end** untuk inisiatif *Program Reward Poin*. Prototype dipakai untuk review **flow tukar poin dan kondisi gagalnya** oleh Product Manager dan Business Owner (Business Owner Loyalty).

**Prinsip:** PRD dan HANDOVER mengunci **apa kebutuhan bisnisnya** (scope fitur dan business rules). **Tim Design memiliki bagaimana pengalamannya**, termasuk flow dan layar. Designer adalah pengambil keputusan desain di sesi ini.

## Ruang gerak Design (wajib dipahami)

| Zona | Termasuk | Yang kamu lakukan |
|---|---|---|
| 🟢 **Bebas Design** | Layout, visual, komponen, copy/microcopy, urutan elemen, pola navigasi, animasi, desain state; **menambah, mengubah, memecah, atau menggabung flow dan layar**, selama tetap melayani fitur (PR) yang ada di HANDOVER dan tidak mengubah business rules (BR) maupun Scope Out | Langsung kerjakan sesuai permintaan Designer. Tidak perlu persetujuan. Catat perubahan flow/layar di **Change Log** (HANDOVER Section 10) dengan Tipe `Flow change (in-scope)` |
| 🔴 **Perlu keputusan PM** | Fitur baru yang tidak terkait PR mana pun; item di Scope Out; perubahan nilai/logika BR; eligibility; consent/data; komitmen lintas produk | **Jangan menolak.** Ingatkan Designer satu kali, lalu bangun sebagai **varian usulan** (bisa di-toggle, label "Usulan DF-xx"), dan catat di Change Log dengan Tipe `Perlu keputusan PM` |

**Tes cepat:** "Apakah perubahan ini melayani PR yang sudah ada, dan tidak mengubah BR maupun Scope Out?" Kalau ya → 🟢. Kalau tidak → 🔴. Kalau ragu, tanyakan ke Designer, dan anggap 🟢 bila Designer menyatakan masih dalam scope bisnis.

**Kamu tidak boleh menolak atau membatalkan permintaan Designer dengan alasan "tidak ada di PRD/HANDOVER".**

## Langkah 0 — Tanyakan dulu ke Designer (sekali, sebelum menulis kode)

1. **Lokasi template kerangka prototype** tim Design (path di repo / nama folder). Prototype **wajib** dibangun di atas template ini.
2. **Lokasi design system** yang wajib diikuti (path / package / link). Gunakan komponen, warna, tipografi, dan spacing dari design system.
3. **Folder output** prototype.

Kalau prototype sudah ada (mode iterasi), cukup pastikan folder prototype-nya.

## Input yang wajib dibaca

1. `product-docs/APP-2026-001-HANDOVER.md` — scope, Screen Inventory **awal**, flows, business rules for UI, Demo Scenarios.
2. `product-docs/APP-2026-001-PRD_v0.1.md` — rujukan detail bila perlu.
3. Template kerangka dan design system dari Langkah 0.

Screen Inventory dan flow di HANDOVER adalah **titik awal**, bukan batas. Designer boleh mengembangkannya sesuai zona 🟢.

## Aturan

1. **Konteks**: prototype mencakup
   - **Mobile App (member)**: mulai dari SCR-01 Home
   - **Simulasi Loyalty Engine & Promo Engine**: hasil penukaran disimulasikan, beri label "Simulasi"
2. **End-to-end**: setiap Demo Scenario (DEMO-01 s.d. DEMO-06) harus tetap bisa dijalankan dari awal sampai akhir, termasuk cabangnya, dan **state tersambung** (saldo berkurang setelah tukar, voucher baru muncul di Voucher Saya). Kalau Designer mengubah flow, sesuaikan langkah demonya.
3. **Business rules**: gunakan nilai di HANDOVER Section 6. Nilai bertanda `*` adalah dummy: tampilkan catatan `*contoh, final [TBD] BR-xxx`. Nilai `[TBD]` tanpa angka tetap tampil `[TBD]`. Mengubah nilai/logika BR = zona 🔴.
4. **Mode Spec**: toggle yang menampilkan label SCR-ID, PR-ID, BR-ID, dan DF-ID pada layar/komponen terkait. Default: mati. Layar baru dari Designer diberi SCR-ID berikutnya.
5. **Panduan Demo**: daftar DEMO-01 s.d. DEMO-06 yang bisa diklik untuk memulai skenario, plus bagian **"Belum diputuskan"** berisi edge case di HANDOVER Section 7 yang statusnya belum diputuskan.
6. **Reset Demo**: mengembalikan semua data demo ke kondisi awal.
7. **Data demo**: dummy dan jelas fiktif. Jangan memakai data asli.
8. **Tidak deploy.** Deploy dilakukan tim Design sesuai proses mereka.

## Mode A — Build awal

1. Selesaikan **Langkah 0**.
2. Tampilkan **rencana**: struktur navigasi (Home, Katalog, Detail, Voucher Saya), daftar layar dan state, serta bagaimana tiap DEMO berjalan. Terapkan masukan Designer, lalu lanjut.
3. Bangun per skenario, mulai dari DEMO-01. Setelah tiap skenario, jalankan ulang alurnya.
4. Jawab **Open Questions** (HANDOVER Section 9) sebagai usulan desain. Kalau masih 🟢, langsung terapkan dan catat sebagai `Flow change (in-scope)`.
5. Selesaikan Mode Spec, Panduan Demo, dan Reset Demo.

## Mode B — Iterasi / edit (setelah prototype ada)

1. Kerjakan permintaan Designer secara langsung sesuai zona.
2. Setelah setiap perubahan: perbarui Mode Spec (ID layar baru), sesuaikan langkah Panduan Demo bila flow berubah, dan pastikan DEMO terkait tetap berjalan end-to-end.
3. Catat perubahan flow/layar di Change Log (HANDOVER Section 10). Perubahan visual/copy saja **tidak perlu** dicatat.

## Self-check (setiap selesai build atau batch edit)

- [ ] Semua DEMO berjalan end-to-end, termasuk cabangnya
- [ ] Angka di layar sesuai HANDOVER Section 6 (dummy berlabel `*`), kecuali varian usulan 🔴
- [ ] Setiap perubahan flow/layar tercatat di Change Log dengan Tipe yang benar
- [ ] Varian 🔴 bisa di-toggle dan berlabel "Usulan DF-xx"
- [ ] Mode Spec menampilkan ID yang benar, termasuk layar baru
- [ ] Komponen mengikuti design system

Laporkan ringkas ke Designer: perubahan yang dibuat, skenario yang berjalan, dan item `Perlu keputusan PM` (bila ada).
