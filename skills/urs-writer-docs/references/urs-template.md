# URS Template (ikuti persis)

Ganti `<...>` dengan isi dari discovery. Jangan menghapus section. Kalau section tidak relevan, tulis "Tidak ada / tidak relevan untuk inisiatif ini." Kalau informasi belum ada, tulis `[TBD]`.

Nama file: `product-docs/<DOCUMENT-ID>_v<versi>.md`, contoh `product-docs/APP-2026-XXX-URS_v0.1.md`.

````markdown
---
title: "User Requirements Specification — <Project Name>"
---

# Document Information

| Field | Value |
|---|---|
| Document ID | <PRODUCT>-<YEAR>-<PROJECT NO>-URS |
| Project ID | <PRODUCT>-<YEAR>-<PROJECT NO> |
| Project Name | <Project Name> |
| Product | <Product> |
| Cluster | <mis. Consumer / Internal / Partner> |
| Document Type | URS — User Requirements Specification |
| Document Owner | <PM / [TBD]> |
| Version | v0.1 |
| Status | Draft |
| Created Date | <DD Bulan YYYY> |
| Last Updated | <DD Bulan YYYY> |
| Related Documents | <— / link> |
| Jira Epic | <[TBD] / key> |
| Reviewer | <nama / role> |
| Approver | <Business Owner> |
| Approval Date | — |

# 1. Background

<Konteks produk, pemicu inisiatif, requester. 1–2 paragraf.>

# 2. Problem Statement

<2–4 kalimat: siapa yang mengalami, masalahnya, bukti, dampaknya ke user dan bisnis.>

# 3. Business Objective

| Objective | Metric | Baseline | Target | Timeframe |
|---|---|---|---|---|
| <...> | <...> | <angka / [TBD]> | <angka / [TBD]> | <...> |

<Definisi metrik bila perlu, misalnya definisi "aktif".>

# 4. Current Condition (AS-IS)

- <Kondisi / proses saat ini>

**Pain points:**

| Pihak | Pain point |
|---|---|
| <...> | <...> |

# 5. Expected Condition (TO-BE)

- <Kondisi yang diharapkan dari perspektif user dan bisnis, tanpa solusi teknis>

# 6. User Groups & User Requirements

## 6.1 User Groups

| User Group | Deskripsi | Peran |
|---|---|---|
| <...> | <...> | <Primary user / Business user / Stakeholder> |

## 6.2 User Requirements

| UR-ID | User Group | Requirement | Priority | Acceptance Indicator | Source |
|---|---|---|---|---|---|
| UR-001 | <...> | <...> | <Must/Should/Could> | <...> | <Discovery / Usulan – dikonfirmasi> |

# 7. Expected Business Outcome

| Outcome | Indikator | Baseline | Target |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

# 8. Constraints, Dependencies & Assumptions

## 8.1 Constraints

- <deadline, budget, regulasi — hanya yang disebutkan user>

## 8.2 Dependencies

- <produk / tim / sistem lain>

## 8.3 Assumptions

- [ASSUMPTION] <...>

## 8.4 Out of Scope

- <...>

# 9. Open Items

| No | Item | Jenis | PIC | Target |
|---|---|---|---|---|
| 1 | <...> | <TBD / Assumption> | <...> | <tanggal / [TBD]> |

# 10. Approval & Change History

## 10.1 Approval

| Role | Nama | Keputusan | Tanggal |
|---|---|---|---|
| Reviewer | <...> | | |
| Approver | <Business Owner> | | |

## 10.2 Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| v0.1 | <tanggal> | <PM> (via skill urs-writer-docs) | Initial draft hasil discovery |

# Lampiran A — Requested Solution / Notes for PRD

<Solusi atau ide fitur yang disebutkan user/requester, dicatat apa adanya sebagai input PRD. Bukan requirement. Tulis "Tidak ada" bila kosong.>

# Lampiran B — Governance Flags & Digital Product Assessment

| Flag | Hasil | Keterangan |
|---|---|---|
| Usulan Documentation Tier | <Tier 1/2/3> | <alasan> |
| SRS trigger | <Ya / Tidak> | <trigger yang terdeteksi> |

| Lensa | Catatan | Status |
|---|---|---|
| <mis. L3 Target realism> | <...> | <Addressed / Open> |

*Tier, SRS trigger, dan assessment adalah usulan; keputusan final mengikuti proses governance organisasi.*
````
