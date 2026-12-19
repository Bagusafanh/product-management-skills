# Jira Publish Report — Program Reward Poin

> **SIMULASI — contoh output.** Tidak ada koneksi ke Jira. Site, project key, dan issue key (`CONTOH-n`) fiktif, hanya untuk ilustrasi format. Saat dipakai sungguhan, issue key hanya diambil dari respons Jira.

| Field | Value |
|---|---|
| Document ID | APP-2026-001-JIRA-PUBLISH-REPORT |
| Version | v0.1 |
| Project ID | APP-2026-001 |
| Sumber | APP-2026-001-TICKETS_v0.1.md · v0.1 · checksum 1f8741c35c36 |
| Jira site | https://example.atlassian.net (SIMULASI) |
| Jira project | CONTOH (SIMULASI) |
| Mode | PUBLISH |
| Run | 20261216-100512 · mulai 16 Desember 2026 10:05 · selesai 10:07 |
| Plan hash | 80c1e575797cece9 |
| Approval | 16 Desember 2026 10:04 · pilihan 1 · "oke publish semua" |
| Manifest | APP-2026-001-JIRA-PUBLISH-MANIFEST.json |
| Prepared via | skill jira-ticket-publisher |

## 1. Ringkasan

| Total | Created | Existing | Skipped | Failed | Conflict | Verified |
|---|---|---|---|---|---|---|
| 31 | 31 | 0 | 0 | 0 | 0 | 31 |

Status run: completed (SIMULASI)

## 2. Source ID → Jira issue

| Ref | Tipe | Parent | Summary | Hasil | Jira key | Link | Verifikasi |
|---|---|---|---|---|---|---|---|
| EP-01 | Epic | — | Program Reward Poin | created | CONTOH-1 | https://example.atlassian.net/browse/CONTOH-1 | verified |
| ST-01 | Story | CONTOH-1 | [PM] Discovery, dokumentasi & delivery | created | CONTOH-2 | https://example.atlassian.net/browse/CONTOH-2 | verified |
| ST-01-PM1 | Subtask | CONTOH-2 | [PM] Susun URS dan PRD | created | CONTOH-3 | https://example.atlassian.net/browse/CONTOH-3 | verified |
| ST-01-PM2 | Subtask | CONTOH-2 | [PM] Tracking plan GA4 | created | CONTOH-4 | https://example.atlassian.net/browse/CONTOH-4 | verified |
| ST-01-PM3 | Subtask | CONTOH-2 | [PM] Putuskan nilai batas harian (BR-002) | created | CONTOH-5 | https://example.atlassian.net/browse/CONTOH-5 | verified |
| ST-01-PM4 | Subtask | CONTOH-2 | [PM] UAT sign-off dan go-live | created | CONTOH-6 | https://example.atlassian.net/browse/CONTOH-6 | verified |
| ST-02 | Story | CONTOH-1 | [Design] Design & prototype | created | CONTOH-7 | https://example.atlassian.net/browse/CONTOH-7 | verified |
| ST-02-DS1 | Subtask | CONTOH-7 | [Design] Prototype end-to-end | created | CONTOH-8 | https://example.atlassian.net/browse/CONTOH-8 | verified |
| ST-02-DS2 | Subtask | CONTOH-7 | [Design] Handback ke PM | created | CONTOH-9 | https://example.atlassian.net/browse/CONTOH-9 | verified |
| ST-02-DS3 | Subtask | CONTOH-7 | [Design] Design review saat implementasi | created | CONTOH-10 | https://example.atlassian.net/browse/CONTOH-10 | verified |
| ST-03 | Story | CONTOH-1 | Lihat saldo poin dan katalog reward | created | CONTOH-11 | https://example.atlassian.net/browse/CONTOH-11 | verified |
| ST-03-BE | Subtask | CONTOH-11 | [BE] API saldo dan katalog reward | created | CONTOH-12 | https://example.atlassian.net/browse/CONTOH-12 | verified |
| ST-03-FEW | Subtask | CONTOH-11 | [FE Web] Kartu poin dan katalog (m-site) | created | CONTOH-13 | https://example.atlassian.net/browse/CONTOH-13 | verified |
| ST-03-FEA | Subtask | CONTOH-11 | [FE App] Kartu poin dan katalog | created | CONTOH-14 | https://example.atlassian.net/browse/CONTOH-14 | verified |
| ST-03-QA | Subtask | CONTOH-11 | [QA] Uji saldo dan katalog | created | CONTOH-15 | https://example.atlassian.net/browse/CONTOH-15 | verified |
| ST-04 | Story | CONTOH-1 | Tukar poin dengan voucher | created | CONTOH-16 | https://example.atlassian.net/browse/CONTOH-16 | verified |
| ST-04-BE | Subtask | CONTOH-16 | [BE] API penukaran poin | created | CONTOH-17 | https://example.atlassian.net/browse/CONTOH-17 | verified |
| ST-04-FEW | Subtask | CONTOH-16 | [FE Web] Detail reward dan bottom sheet tukar (m-site) | created | CONTOH-18 | https://example.atlassian.net/browse/CONTOH-18 | verified |
| ST-04-FEA | Subtask | CONTOH-16 | [FE App] Detail reward dan bottom sheet tukar | created | CONTOH-19 | https://example.atlassian.net/browse/CONTOH-19 | verified |
| ST-04-QA | Subtask | CONTOH-16 | [QA] Uji alur tukar poin | created | CONTOH-20 | https://example.atlassian.net/browse/CONTOH-20 | verified |
| ST-05 | Story | CONTOH-1 | Tangani batas harian dan kegagalan penukaran | created | CONTOH-21 | https://example.atlassian.net/browse/CONTOH-21 | verified |
| ST-05-BE | Subtask | CONTOH-21 | [BE] Batas harian dan penanganan gagal | created | CONTOH-22 | https://example.atlassian.net/browse/CONTOH-22 | verified |
| ST-05-FEW | Subtask | CONTOH-21 | [FE Web] State batas harian dan gagal (m-site) | created | CONTOH-23 | https://example.atlassian.net/browse/CONTOH-23 | verified |
| ST-05-FEA | Subtask | CONTOH-21 | [FE App] State batas harian dan gagal | created | CONTOH-24 | https://example.atlassian.net/browse/CONTOH-24 | verified |
| ST-05-QA | Subtask | CONTOH-21 | [QA] Uji batas harian dan kegagalan | created | CONTOH-25 | https://example.atlassian.net/browse/CONTOH-25 | verified |
| ST-06 | Story | CONTOH-1 | Lihat Voucher Saya | created | CONTOH-26 | https://example.atlassian.net/browse/CONTOH-26 | verified |
| ST-06-BE | Subtask | CONTOH-26 | [BE] API daftar voucher member | created | CONTOH-27 | https://example.atlassian.net/browse/CONTOH-27 | verified |
| ST-06-FEW | Subtask | CONTOH-26 | [FE Web] Halaman Voucher Saya (m-site) | created | CONTOH-28 | https://example.atlassian.net/browse/CONTOH-28 | verified |
| ST-06-FEA | Subtask | CONTOH-26 | [FE App] Layar Voucher Saya | created | CONTOH-29 | https://example.atlassian.net/browse/CONTOH-29 | verified |
| ST-06-QA | Subtask | CONTOH-26 | [QA] Uji Voucher Saya | created | CONTOH-30 | https://example.atlassian.net/browse/CONTOH-30 | verified |
| ST-06-QA2 | Subtask | CONTOH-26 | [QA] Regresi end-to-end dan tracking | created | CONTOH-31 | https://example.atlassian.net/browse/CONTOH-31 | verified |

*Issue key hanya dari respons tool Jira; baris tanpa key berarti issue tidak dibuat. Di contoh ini semua key fiktif.*

## 3. Link & transisi

| Operasi | Tiket | Hasil |
|---|---|---|
| Link "Blocks" | CONTOH-11 (ST-03) blocks CONTOH-16 (ST-04) | created |
| Link "Blocks" | CONTOH-16 (ST-04) blocks CONTOH-21 (ST-05) | created |
| Link "Blocks" | CONTOH-16 (ST-04) blocks CONTOH-26 (ST-06) | created |
| Transisi ke Done | ST-01-PM1, ST-01-PM2, ST-02-DS1, ST-02-DS2 | Tidak dijalankan (tidak ada approval terpisah) |

## 4. Error

Tidak ada.

## 5. Warning

| Kode | Tiket | Pesan |
|---|---|---|
| W-TRANS | ST-01-PM1, ST-01-PM2, ST-02-DS1, ST-02-DS2 | Status sumber Done, issue dibuat dengan status awal workflow |

## 6. Langkah pemulihan

Tidak diperlukan. Untuk memindahkan 4 subtask ke Done, minta transisi dengan approval terpisah.

## 7. Catatan

- Tidak ada issue yang dihapus, ditimpa, atau ditransisikan tanpa approval.
- Assignee, sprint, story point, estimate tidak diisi.
- Contoh ini SIMULASI: tidak ada panggilan ke Jira.
