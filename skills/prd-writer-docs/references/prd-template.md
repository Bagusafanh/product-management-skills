# PRD Template — Core + Conditional (ikuti persis)

Nama file: `product-docs/<DOCUMENT-ID>_v<versi>.md`, contoh `product-docs/APP-2026-XXX-PRD_v0.1.md`. Project ID **sama** dengan URS.

## Aturan Conditional

| Section | Aktif bila | Kalau tidak aktif |
|---|---|---|
| 7.2 Cross-system Flow | Ada integrasi lintas produk/sistem | Hapus sub-section |
| 9.1 State Diagram | Ada siklus status | Hapus sub-section |
| 10 UI/UX Reference | Selalu ditulis; isi "Belum tersedia — lihat Lampiran A" bila kosong | — |
| 11 Edge Cases | Ada SRS trigger, **atau** user membahas edge case | Tulis "Tidak relevan untuk inisiatif ini." |
| 13 Tracking & Analytics | Tier 2–3, **atau** ada metrik leading | Tulis "Mengikuti tracking standar produk." |
| 14 Dependencies & Risks | Ada dependency/risiko yang dibahas | Tulis "Tidak ada yang teridentifikasi." |
| 15 Release Strategy | Ada pilot/A-B/rollout bertahap/kesiapan operasional | Tulis "Rilis penuh standar." |

Penomoran section **tidak berubah**, walaupun isinya "tidak relevan", agar konsisten antar-PRD.

````markdown
---
title: "Product Requirements Document — <Project Name>"
---

# Document Information

| Field | Value |
|---|---|
| Document ID | <PRODUCT>-<YEAR>-<PROJECT NO>-PRD |
| Project ID | <PRODUCT>-<YEAR>-<PROJECT NO> |
| Project Name | <...> |
| Product | <...> |
| Cluster | <...> |
| Document Type | PRD — Product Requirements Document |
| Document Owner | <PM> |
| Version | v0.1 |
| Status | Draft |
| Created Date | <DD Bulan YYYY> |
| Last Updated | <DD Bulan YYYY> |
| Related Documents | <URS Document ID> <versi> (<status>) |
| Jira Epic | <[TBD] / key> |
| Reviewer | <UI/UX, Engineering, BO> |
| Approver | <Product Lead dan/atau Business Owner> |
| Approval Date | — |

# 1. Executive Summary

<3–5 kalimat: solusi, untuk siapa, masalah yang dijawab, target, cara rilis.>

## 1.1 Solution Approach & Rationale

| Item | Isi |
|---|---|
| Pendekatan | <...> |
| Dasar keputusan | <...> |
| Insight pendukung | <...> |
| Alternatif yang dipertimbangkan | <... / Tidak ada> |
| Catatan | <risiko evidence & mitigasi> |

# 2. Background & Problem Statement

*Diwarisi dari URS <Document ID> <versi>.*

<Ringkasan problem dari URS.>

# 3. Product Objective

<Dari URS.>

# 4. Success Metrics & KPI

| Jenis | Metrik | Baseline | Target |
|---|---|---|---|
| Lagging | <dari URS> | <...> | <...> |
| Leading | <...> | <...> | <...> |
| Guardrail | <...> | <...> | <...> |

# 5. Target User

| User Group | Peran |
|---|---|
| <...> | <...> |

# 6. Scope In & Scope Out

| Scope In (MVP) | Scope Out |
|---|---|
| <...> | <...> |

<Fase berikutnya bila ada.>

# 7. User Journey & Process Flow

<Langkah bernomor.>

## 7.1 User Journey Flow

```mermaid
flowchart TD
    ...
```

## 7.2 Cross-system Flow

```mermaid
sequenceDiagram
    ...
```

# 8. Feature Requirements

| PR-ID | Fitur | Requirement | Priority | Menjawab UR |
|---|---|---|---|---|
| PR-001 | <...> | <...> | <Must/Should/Could> | <UR-xxx> |

# 9. Business Rules

| BR-ID | Aturan | Nilai | Terkait |
|---|---|---|---|
| BR-001 | <...> | <nilai / [TBD]> | <PR-xxx> |

## 9.1 State Diagram

```mermaid
flowchart LR
    ...
```

# 10. UI/UX Reference

<Link/desain atau "Belum tersedia — lihat Lampiran A.">

# 11. Edge Cases & Error Scenarios

| # | Skenario | Perlakuan |
|---|---|---|
| 1 | <...> | <... / [TBD]> |

# 12. Acceptance Criteria

| PR-ID | Acceptance Criteria (feature-level) |
|---|---|
| PR-001 | Given <...>, when <...>, then <...>. |

# 13. Tracking & Analytics

| Kebutuhan pengukuran | Untuk metrik |
|---|---|
| <...> | <...> |

# 14. Dependencies & Risks

| Jenis | Item | Dampak |
|---|---|---|
| <Dependency/Risk> | <...> | <...> |

# 15. Release Strategy

<Tahapan rilis, kriteria go/no-go, kesiapan operasional & PIC.>

# 16. Requirement Coverage (URS → PRD)

| UR-ID | Requirement URS | Di-cover oleh | Status |
|---|---|---|---|
| UR-001 | <...> | <PR-xxx> | <Covered / Deferred (alasan)> |

# 17. Open Items

| No | Item | PIC | Target |
|---|---|---|---|
| 1 | <...> | <...> | <...> |

# 18. Approval & Change History

## 18.1 Approval

| Role | Nama | Keputusan | Tanggal |
|---|---|---|---|
| Reviewer | <...> | | |
| Approver | <...> | | |

## 18.2 Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| v0.1 | <tanggal> | <PM> (via skill prd-writer-docs) | Initial draft dari URS <versi> + solution discovery |

# Lampiran A — Refinement Question Pack

| # | Pertanyaan | Untuk | Terkait | Jawaban |
|---|---|---|---|---|
| 1 | <...> | <UI/UX / Eng/SA / Tech Lead / Data / Legal> | <PR/BR> | <kosong sampai refinement> |

# Lampiran B — Governance Flags & Digital Product Assessment

| Flag | Hasil | Keterangan |
|---|---|---|
| Documentation Tier | <...> | <...> |
| SRS | <Wajib / Tidak> | <trigger> |
| Template | <Core + Conditional aktif: ...> | |

| Lensa | Catatan | Status |
|---|---|---|
| <...> | <...> | <Addressed / Open> |

*Tier, SRS, dan assessment adalah usulan; keputusan final mengikuti proses governance organisasi.*
````
