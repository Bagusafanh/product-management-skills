# HANDOVER Template (ikuti persis)

Nama file: `product-docs/<PROJECT-ID>-HANDOVER.md`. Jangan menghapus section. Kalau kosong, tulis "Tidak ada."

````markdown
# Design Handover — <Project Name>

| Field | Value |
|---|---|
| Document ID | <PROJECT-ID>-HANDOVER |
| Project ID | <PROJECT-ID> |
| Product / Cluster | <...> / <...> |
| Source Documents | <URS ID> <versi> (<status>) · <PRD ID> <versi> (<status>) |
| Prepared by | <PM> (via skill handover-design-prototype) |
| Prepared for | Tim Design |
| Date | <DD Bulan YYYY> |

**Aturan dasar:** PRD mengunci **apa kebutuhan bisnisnya** (scope fitur & business rules). **Tim Design memiliki bagaimana pengalamannya**, termasuk flow dan layar, selama masih dalam scope bisnis (lihat Section 3.1). Perubahan flow dicatat di **Section 10 — Change Log**; hanya perubahan di luar scope yang perlu keputusan PM.

---

## 1. Context Summary

<Problem, solusi, user & aktor internal, lintas produk. 1 paragraf.>

**Target bisnis:** <lagging metric dari PRD>.

## 2. Prototype Goal & Audience

| Item | Isi |
|---|---|
| Tujuan | <mis. Memvalidasi detail flow end-to-end, POV user dan internal> |
| Reviewer | Product Manager + Business Owner (<nama/role>) |
| Yang divalidasi | <...> |
| Yang **tidak** divalidasi | Nilai dan aturan bisnis yang masih [TBD] |

## 3. Prototype Scope

| In Scope | Out of Scope |
|---|---|
| Seluruh fitur PRD: <PR range> | <dari PRD Scope Out> |
| POV user: <platform> | Edge case yang perlakuannya masih [TBD] (Section 7) |
| POV internal: <platform> | Integrasi teknis nyata |
| Titik sentuh lintas produk: <produk> (simulasi) | |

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
| SCR-01 | <...> | <App/Web/CMS/Simulasi X> | <...> | <...> |

## 5. User Flows

*Disalin dari PRD.*

**5.1 <judul> (PRD <section>)**

```mermaid
<salin dari PRD>
```

## 6. Business Rules for UI

| BR-ID | Aturan | Nilai di PRD | Tampil di prototype |
|---|---|---|---|
| BR-001 | <...> | <Final / nilai / [TBD]> | <sesuai aturan / `nilai*` / `[TBD]`> |

**Kebijakan dummy (wajib):**
- Setiap nilai bertanda `*` adalah **contoh**, bukan keputusan. Tampilkan catatan `*contoh, final [TBD] BR-xxx` di layar atau di Mode Spec.
- Gunakan nilai dummy yang sama di semua layar dan demo.
- Mengubah nilai/logika BR termasuk zona 🔴 (Section 3.1). Kalau flow membutuhkan aturan yang tidak ada, catat di Section 10 sebagai `Perlu keputusan PM`.

## 7. States & Edge Cases

| Kondisi | Layar | Status di prototype |
|---|---|---|
| <...> | <SCR> | Diprototype (DEMO-xx) / **Belum diputuskan**, tampil di Panduan Demo |

## 8. Demo Scenarios

| DEMO-ID | Skenario end-to-end | Layar | Acceptance Criteria PRD |
|---|---|---|---|
| DEMO-01 | <... Cabang: ...> | <SCR> | <PR/BR> |

## 9. Open Questions for Design

| # | Pertanyaan | Asal |
|---|---|---|
| OQ-01 | <...> | <PRD Lampiran A #x / Gap Gx> |

Design boleh langsung menerapkan jawabannya bila masih zona 🟢, lalu mencatatnya di Section 10.

## 10. Change Log (Flow Changes & Design Findings)

*Diisi tim Design selama membuat dan mengedit prototype. Perubahan visual/copy saja tidak perlu dicatat.*

| DF-ID | Tipe | Perubahan / temuan | Dampak ke (SCR/PR/BR/Flow) | Status |
|---|---|---|---|---|
| DF-01 | <Flow change (in-scope) / Perlu keputusan PM> | | | <Info / Usulan → PM> |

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
- [ ] Keputusan atas nilai [TBD] (<daftar BR>) dicatat untuk revisi PRD
````
