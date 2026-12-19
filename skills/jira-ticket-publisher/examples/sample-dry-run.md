# Dry Run — Publish Jira · APP-2026-001

> **SIMULASI.** Contoh ini dibuat tanpa koneksi Jira. Site, project, dan hasil pencarian duplikat adalah data fiktif untuk ilustrasi format.
> **DRY RUN — tidak ada issue yang dibuat atau diubah.**

| Item | Nilai |
|---|---|
| Jira site | Contoh Perusahaan (https://contoh-perusahaan.atlassian.net) |
| Jira project | RWD · Reward · company-managed |
| Sumber | sample-ticket-input.md · v0.2 · checksum 1474bcbb |
| Status tiket sumber | Approved |
| Epic / Story / Subtask | 1 / 4 / 10 |
| Rencana | CREATE 15 · EXISTS 0 · CONFLICT 0 · SKIP 0 · BLOCKED 0 |
| Validasi | ERROR 0 · WARNING 2 · INFO 2 |
| Plan hash | `c49e4d82f55db8ad` |

## Field mapping

| Sumber | Jira | Catatan |
|---|---|---|
| Ticket Ref | Label `jtp-app-2026-001-<ref>` + baris Source | Kunci anti-duplikat |
| Summary | Summary | Apa adanya (prefix [BE], [FE Web], …) |
| Issue Type | Epic / Story / Subtask | Hasil discovery level 1 / 0 / −1 |
| Parent Ref | parent | Issue key setelah dibuat |
| User Story, Description, Checklist, Notes | Description | Per section |
| Acceptance Criteria | Description, section "Acceptance Criteria" | Project tidak punya custom field AC |
| Role | Label `role-backend`, `role-frontend-web`, … | Strategi: prefix judul + label |
| Links | Description, section "Traceability" | |
| Depends on | Issue link "Blocks" | Tool link tersedia |
| Priority | High / Medium / Low | Nama sama di skema project |
| Labels, Platform | Labels | `program-reward`, `mvp`, `platform-web`, `platform-app` |
| Status | Tidak diset | Transisi ke Done untuk 3 subtask **tidak** termasuk plan ini |

Tidak dikirim: assignee, story points, sprint, estimate.

## Hierarki & rencana per tiket

| # | Ref | Tipe Jira | Parent | Summary | Rencana |
|---|---|---|---|---|---|
| 1 | EP-01 | Epic | — | Program Reward | CREATE |
| 2 | ST-01 | Story | EP-01 | [PM] Discovery, dokumentasi & delivery | CREATE |
| 3 | ST-01-PM1 | Subtask | ST-01 | [PM] Susun URS | CREATE |
| 4 | ST-01-PM2 | Subtask | ST-01 | [PM] Susun PRD | CREATE |
| 5 | ST-02 | Story | EP-01 | [Design] Design & prototype | CREATE |
| 6 | ST-02-DS1 | Subtask | ST-02 | [Design] UI design | CREATE |
| 7 | ST-03 | Story | EP-01 | Lihat saldo dan katalog reward | CREATE |
| 8 | ST-03-BE | Subtask | ST-03 | [BE] Data saldo & katalog | CREATE |
| 9 | ST-03-FEW | Subtask | ST-03 | [FE Web] Halaman reward | CREATE |
| 10 | ST-03-FEA | Subtask | ST-03 | [FE App] Halaman reward | CREATE |
| 11 | ST-03-QA | Subtask | ST-03 | [QA] Uji halaman reward | CREATE |
| 12 | ST-04 | Story | EP-01 | Tukar poin menjadi voucher | CREATE |
| 13 | ST-04-BE | Subtask | ST-04 | [BE] Proses penukaran poin | CREATE |
| 14 | ST-04-FEA | Subtask | ST-04 | [FE App] Alur tukar poin | CREATE |
| 15 | ST-04-QA | Subtask | ST-04 | [QA] Uji alur tukar poin | CREATE |

## Operasi lain

| Operasi | Tiket | Status |
|---|---|---|
| Link "Blocks" | ST-03 blocks ST-04 | Termasuk plan |
| Transisi ke Done | ST-01-PM1, ST-01-PM2, ST-02-DS1 (status Done di sumber) | **Tidak termasuk** — butuh approval terpisah |

## Temuan validasi

| Kode | Tingkat | Tiket | Pesan | Tindakan |
|---|---|---|---|---|
| S09 | WARNING | ST-04 | AC1 masih memuat `[TBD]` (BR-004) | Tetap dipublish apa adanya, atau tunda ST-04 |
| J11 | WARNING | ST-01-PM1, ST-01-PM2, ST-02-DS1 | Status sumber Done; tidak ditransisikan tanpa approval | Setujui transisi terpisah bila perlu |
| J08 | INFO | semua | Pencarian label `jtp-app-2026-001-*` di RWD: 0 hasil | — |
| — | INFO | — | Izin create akan terbukti pada operasi pertama | — |

## Contoh payload

```markdown
Summary: [BE] Data saldo & katalog
Issue type: Subtask · Parent: ST-03 → <key Story setelah dibuat>
Labels: jtp-app-2026-001-st-03-be, role-backend
Description:
**Source:** APP-2026-001 · ST-03-BE · sample-ticket-input.md v0.2

## Description
Menyediakan data saldo dan katalog untuk SCR-01, SCR-02.

## Checklist
- [ ] Saldo real-time
- [ ] Katalog aktif saja

## Traceability
BR-001
```
