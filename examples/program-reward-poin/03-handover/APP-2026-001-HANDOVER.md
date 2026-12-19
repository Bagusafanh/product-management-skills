# Design Handover — Program Reward Poin

| Field | Value |
|---|---|
| Document ID | APP-2026-001-HANDOVER |
| Project ID | APP-2026-001 |
| Product / Cluster | TokoContoh App / Consumer |
| Source Documents | APP-2026-001-URS v0.2 (Approved) · APP-2026-001-PRD v0.1 (Draft) |
| Prepared by | PM (via skill handover-design-prototype) |
| Prepared for | Tim Design |
| Date | 6 Desember 2026 |

**Aturan dasar:** PRD mengunci **apa kebutuhan bisnisnya** (scope fitur & business rules). **Tim Design memiliki bagaimana pengalamannya**, termasuk flow dan layar, selama masih dalam scope bisnis (lihat Section 3.1). Perubahan flow dicatat di **Section 10 — Change Log**; hanya perubahan di luar scope yang perlu keputusan PM.

---

## 1. Context Summary

Member TokoContoh punya poin dari transaksi tetapi tidak bisa melihat atau memakainya di aplikasi. Solusinya: kartu saldo poin di Home, katalog reward, penukaran poin menjadi voucher belanja, dan halaman Voucher Saya. Penukaran melibatkan Loyalty Engine (saldo & potong poin) dan Promo Engine (voucher), yang di prototype cukup disimulasikan.

**Target bisnis:** repeat purchase 30 hari 18% → 24% dalam 6 bulan.

## 2. Prototype Goal & Audience

| Item | Isi |
|---|---|
| Tujuan | Memvalidasi flow end-to-end tukar poin dari sudut pandang member, termasuk kondisi gagal |
| Reviewer | Product Manager + Business Owner Loyalty (contoh) |
| Yang divalidasi | Kejelasan saldo, cara memilih reward, konfirmasi penukaran, pesan saat gagal, daftar voucher |
| Yang **tidak** divalidasi | Nilai batas harian (BR-002, masih [TBD]) dan budget voucher |

## 3. Prototype Scope

| In Scope | Out of Scope |
|---|---|
| Seluruh fitur PRD: PR-001 s.d. PR-004 | PR-005 Bagikan voucher (fase 2) |
| POV user: Mobile App (Web m-site memakai desain yang sama) | Poin sebagai potongan saat checkout |
| POV internal: tidak ada (CMS Promo sudah ada) | Integrasi teknis nyata |
| Titik sentuh lintas produk: Loyalty Engine & Promo Engine (simulasi) | Versi desktop web |

### 3.1 Ruang gerak Design

| Zona | Termasuk | Perlakuan |
|---|---|---|
| 🟢 Bebas Design | Layout, visual, copy, pola navigasi, desain state; **menambah/mengubah/memecah/menggabung flow dan layar** selama tetap melayani PR yang ada dan tidak mengubah BR maupun Scope Out | Langsung dikerjakan; perubahan flow/layar dicatat di Section 10 sebagai `Flow change (in-scope)` |
| 🔴 Perlu keputusan PM | Fitur di luar PR yang ada, item Scope Out, perubahan nilai/logika BR, eligibility, consent/data, komitmen lintas produk | Dibangun sebagai varian usulan (DF-xx, bisa di-toggle) dan dicatat sebagai `Perlu keputusan PM` |

Tes cepat: *"Apakah perubahan ini melayani PR yang sudah ada, dan tidak mengubah BR maupun Scope Out?"* Ya → 🟢.

## 4. Screen Inventory

Daftar **awal** yang diturunkan dari PRD, bukan batas. Design boleh menambah, mengubah, memecah, atau menggabung layar sesuai Section 3.1.

| SCR-ID | Layar | Platform | Tujuan | PR / BR |
|---|---|---|---|---|
| SCR-01 | Home (kartu poin) | App | Menampilkan saldo poin dan akses ke katalog | PR-001, BR-006 |
| SCR-02 | Katalog Reward | App | Daftar reward, harga poin, status stok | PR-002, BR-004, BR-005 |
| SCR-03 | Detail Reward | App | Info reward, syarat, tombol tukar | PR-003, BR-003 |
| SCR-04 | Konfirmasi Tukar | App | Konfirmasi poin yang akan dipotong | PR-003, BR-001, BR-002 |
| SCR-05 | Voucher Berhasil | App | Menampilkan voucher yang terbit | PR-003, BR-003 |
| SCR-06 | Voucher Saya | App | Daftar voucher dan riwayat penukaran | PR-004, BR-003 |

## 5. User Flows

*Disalin dari PRD v0.1.*

**5.1 Melihat poin & menukar reward (PRD 7.1)**

```mermaid
flowchart TD
    A([Buka Home<br/>PR-001]) --> B[Katalog reward<br/>PR-002]
    B --> C[Detail reward<br/>PR-003]
    C --> D{Poin cukup?<br/>BR-004}
    D -- Tidak --> E[Tombol nonaktif]
    D -- Ya --> F[Layar konfirmasi]
    F --> G{Stok & batas?<br/>BR-002, BR-005}
    G -- Tidak --> H[Pesan habis/batas]
    G -- Ya --> I[Voucher terbit<br/>BR-001]
```

## 6. Business Rules for UI

| BR-ID | Aturan | Nilai di PRD | Tampil di prototype |
|---|---|---|---|
| BR-001 | Poin dipotong hanya setelah voucher terbit | Final | Sesuai aturan |
| BR-002 | Batas penukaran per hari | [TBD] | `3*` |
| BR-003 | Masa berlaku voucher | 30 hari | 30 hari |
| BR-004 | Harga poin per reward dari CMS Promo | Dikonfigurasi | Contoh: 5.000 / 10.000 / 20.000 poin* |
| BR-005 | Stok 0 → "Habis", tidak bisa ditukar | Final | Sesuai aturan |
| BR-006 | Saldo real-time | Final | Saldo dummy `12.500*` |

**Kebijakan dummy (wajib):**
- Setiap nilai bertanda `*` adalah **contoh**, bukan keputusan. Tampilkan catatan `*contoh, final [TBD] BR-xxx` di layar atau di Mode Spec.
- Gunakan nilai dummy yang sama di semua layar dan demo.
- Mengubah nilai/logika BR termasuk zona 🔴 (Section 3.1). Kalau flow membutuhkan aturan yang tidak ada, catat di Section 10 sebagai `Perlu keputusan PM`.

## 7. States & Edge Cases

| Kondisi | Layar | Status di prototype |
|---|---|---|
| Saldo kurang dari harga reward | SCR-03 | Diprototype (DEMO-02) |
| Stok habis saat konfirmasi | SCR-04 | Diprototype (DEMO-03) |
| Batas harian tercapai | SCR-04 | Diprototype (DEMO-04) |
| Gagal jaringan/sistem saat tukar | SCR-04 | Diprototype (DEMO-05) |
| Belum ada voucher | SCR-06 | Diprototype (DEMO-06) |
| Voucher kedaluwarsa | SCR-06 | Diprototype (status di daftar) |

## 8. Demo Scenarios

| DEMO-ID | Skenario end-to-end | Layar | Acceptance Criteria PRD |
|---|---|---|---|
| DEMO-01 | Tukar poin berhasil: Home → Katalog → Detail → Konfirmasi → Voucher Berhasil → Voucher Saya | SCR-01…06 | PR-001, PR-002, PR-003, PR-004 |
| DEMO-02 | Saldo tidak cukup: tombol tukar nonaktif + info kekurangan poin | SCR-03 | PR-003, BR-004 |
| DEMO-03 | Stok habis saat konfirmasi: pesan habis, poin tetap | SCR-04 | BR-001, BR-005 |
| DEMO-04 | Batas harian tercapai | SCR-04 | BR-002 |
| DEMO-05 | Gagal jaringan lalu "Coba Lagi" berhasil, tidak dobel | SCR-04, SCR-05 | PR-003, BR-001 |
| DEMO-06 | Voucher Saya kosong | SCR-06 | PR-004 |

## 9. Open Questions for Design

| # | Pertanyaan | Asal |
|---|---|---|
| OQ-01 | Apakah konfirmasi tukar lebih jelas sebagai layar terpisah atau bottom sheet di Detail? | PRD Lampiran A |
| OQ-02 | Bagaimana menampilkan kekurangan poin agar member termotivasi belanja? | PRD §11 #1 |

Design boleh langsung menerapkan jawabannya bila masih zona 🟢, lalu mencatatnya di Section 10.

## 10. Change Log (Flow Changes & Design Findings)

*Diisi tim Design selama membuat dan mengedit prototype. Perubahan visual/copy saja tidak perlu dicatat.*

| DF-ID | Tipe | Perubahan / temuan | Dampak ke (SCR/PR/BR/Flow) | Status |
|---|---|---|---|---|
| DF-01 | Flow change (in-scope) | Konfirmasi tukar menjadi bottom sheet di Detail Reward (jawaban OQ-01) | SCR-04 digabung ke SCR-03; flow 5.1 | Info |
| DF-02 | Perlu keputusan PM | Pengingat voucher akan kedaluwarsa (H-3) | PR-004 (di luar scope MVP) | Usulan → PM |

- `Flow change (in-scope)` → status `Info`: tidak perlu persetujuan; PM menyelaraskan flow PRD dan tracking pada revisi berikutnya.
- `Perlu keputusan PM` → status `Usulan → PM` · `Disetujui (masuk PRD vX)` · `Ditolak (alasan)`.

## 11. Review Checklist (PM + Business Owner)

- [ ] Semua DEMO dapat dijalankan end-to-end
- [ ] Alur di prototype masih dalam scope bisnis; perubahan flow tercatat di Section 10
- [ ] Semua nilai dummy berlabel `*` dan tidak dianggap keputusan
- [ ] Edge case yang belum diputuskan terlihat di Panduan Demo
- [ ] Mode Spec menampilkan SCR/PR/BR/DF-ID
- [ ] Setiap DF `Perlu keputusan PM` diputuskan: disetujui (→ revisi PRD lewat `prd-writer-docs`) atau ditolak
- [ ] Flow change (in-scope) dibawa ke revisi PRD (flowchart) dan tracking plan
- [ ] Keputusan atas nilai [TBD] (BR-002) dicatat untuk revisi PRD
