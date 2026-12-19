# Dry Run — Publish Jira · APP-2026-001

> **SIMULASI — contoh output.** Tidak ada koneksi ke Jira. Site, project key, dan issue key (`CONTOH-n`) fiktif, hanya untuk ilustrasi format. Saat dipakai sungguhan, issue key hanya diambil dari respons Jira.

> **DRY RUN — tidak ada issue yang dibuat atau diubah.**

| Item | Nilai |
|---|---|
| Jira site | Contoh (https://example.atlassian.net) |
| Jira project | CONTOH · Contoh Reward Poin · team-managed |
| Sumber | APP-2026-001-TICKETS_v0.1.md · v0.1 · checksum 1f8741c3 |
| Status tiket sumber | Approved |
| Epic / Story / Subtask | 1 / 6 / 24 |
| Rencana | CREATE 31 · EXISTS 0 · CONFLICT 0 · SKIP 0 · BLOCKED 0 |
| Validasi | ERROR 0 · WARNING 0 · INFO 0 |
| Plan hash | 80c1e575797cece9 |

## Field mapping

| Sumber | Jira | Catatan |
|---|---|---|
| Summary | Summary | |
| User Story + AC + Description + Checklist + Notes | Description | Digabung berurutan dengan heading |
| Priority | Priority | High/Medium/Low |
| Labels | Labels | + label sumber `jtp-app-2026-001-<ref>` |
| Role | Labels | `role-<role>` |
| Parent | Parent | Epic → Story → Subtask |

Strategi role: label `role-<role>` · Tidak dikirim: assignee, story points, sprint, estimate.

## Hierarki & rencana per tiket

| # | Ref | Tipe Jira | Parent | Summary | Rencana | Jira key (bila EXISTS) | Catatan |
|---|---|---|---|---|---|---|---|
| 1 | EP-01 | Epic | — | Program Reward Poin | CREATE | — | |
| 2 | ST-01 | Story | EP-01 | [PM] Discovery, dokumentasi & delivery | CREATE | — | |
| 3 | ST-01-PM1 | Subtask | ST-01 | [PM] Susun URS dan PRD | CREATE | — | |
| 4 | ST-01-PM2 | Subtask | ST-01 | [PM] Tracking plan GA4 | CREATE | — | |
| 5 | ST-01-PM3 | Subtask | ST-01 | [PM] Putuskan nilai batas harian (BR-002) | CREATE | — | |
| 6 | ST-01-PM4 | Subtask | ST-01 | [PM] UAT sign-off dan go-live | CREATE | — | |
| 7 | ST-02 | Story | EP-01 | [Design] Design & prototype | CREATE | — | |
| 8 | ST-02-DS1 | Subtask | ST-02 | [Design] Prototype end-to-end | CREATE | — | |
| 9 | ST-02-DS2 | Subtask | ST-02 | [Design] Handback ke PM | CREATE | — | |
| 10 | ST-02-DS3 | Subtask | ST-02 | [Design] Design review saat implementasi | CREATE | — | |
| 11 | ST-03 | Story | EP-01 | Lihat saldo poin dan katalog reward | CREATE | — | |
| 12 | ST-03-BE | Subtask | ST-03 | [BE] API saldo dan katalog reward | CREATE | — | |
| 13 | ST-03-FEW | Subtask | ST-03 | [FE Web] Kartu poin dan katalog (m-site) | CREATE | — | |
| 14 | ST-03-FEA | Subtask | ST-03 | [FE App] Kartu poin dan katalog | CREATE | — | |
| 15 | ST-03-QA | Subtask | ST-03 | [QA] Uji saldo dan katalog | CREATE | — | |
| 16 | ST-04 | Story | EP-01 | Tukar poin dengan voucher | CREATE | — | |
| 17 | ST-04-BE | Subtask | ST-04 | [BE] API penukaran poin | CREATE | — | |
| 18 | ST-04-FEW | Subtask | ST-04 | [FE Web] Detail reward dan bottom sheet tukar (m-site) | CREATE | — | |
| 19 | ST-04-FEA | Subtask | ST-04 | [FE App] Detail reward dan bottom sheet tukar | CREATE | — | |
| 20 | ST-04-QA | Subtask | ST-04 | [QA] Uji alur tukar poin | CREATE | — | |
| 21 | ST-05 | Story | EP-01 | Tangani batas harian dan kegagalan penukaran | CREATE | — | |
| 22 | ST-05-BE | Subtask | ST-05 | [BE] Batas harian dan penanganan gagal | CREATE | — | |
| 23 | ST-05-FEW | Subtask | ST-05 | [FE Web] State batas harian dan gagal (m-site) | CREATE | — | |
| 24 | ST-05-FEA | Subtask | ST-05 | [FE App] State batas harian dan gagal | CREATE | — | |
| 25 | ST-05-QA | Subtask | ST-05 | [QA] Uji batas harian dan kegagalan | CREATE | — | |
| 26 | ST-06 | Story | EP-01 | Lihat Voucher Saya | CREATE | — | |
| 27 | ST-06-BE | Subtask | ST-06 | [BE] API daftar voucher member | CREATE | — | |
| 28 | ST-06-FEW | Subtask | ST-06 | [FE Web] Halaman Voucher Saya (m-site) | CREATE | — | |
| 29 | ST-06-FEA | Subtask | ST-06 | [FE App] Layar Voucher Saya | CREATE | — | |
| 30 | ST-06-QA | Subtask | ST-06 | [QA] Uji Voucher Saya | CREATE | — | |
| 31 | ST-06-QA2 | Subtask | ST-06 | [QA] Regresi end-to-end dan tracking | CREATE | — | |

## Operasi lain yang diusulkan

| Operasi | Tiket | Butuh approval terpisah |
|---|---|---|
| Link "Blocks" | ST-04 ← ST-03 | Tidak (bagian plan) |
| Link "Blocks" | ST-05 ← ST-04 | Tidak (bagian plan) |
| Link "Blocks" | ST-06 ← ST-04 | Tidak (bagian plan) |
| Transisi ST-01-PM1, ST-01-PM2, ST-02-DS1, ST-02-DS2 ke Done | 4 subtask | **Ya** (tidak dijalankan di contoh ini) |

## Temuan validasi

Tidak ada.

## Approval

Pilih salah satu:
1. Publish semua tiket sesuai plan ini
2. Publish sebagian (sebutkan ref)
3. Ubah mapping dulu
4. Jalankan ulang dry run
5. Batal

*Approval berlaku hanya untuk plan hash `80c1e575797cece9`. Bila sumber atau mapping berubah, dry run diulang.*
