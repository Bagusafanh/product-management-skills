# Jira Publish Report — Program Reward

> **SIMULASI.** Laporan contoh. Issue key `RWD-41` … `RWD-55` dan URL adalah data fiktif untuk ilustrasi; pada eksekusi nyata key hanya berasal dari respons tool Jira.

| Field | Value |
|---|---|
| Document ID | APP-2026-001-JIRA-PUBLISH-REPORT |
| Version | v0.2 |
| Project ID | APP-2026-001 |
| Sumber | sample-ticket-input.md · v0.2 · checksum 1474bcbb |
| Jira site | https://contoh-perusahaan.atlassian.net |
| Jira project | RWD |
| Mode | PUBLISH |
| Run | 20261217-101500 · mulai 10:15 · selesai 10:19 |
| Plan hash | `c49e4d82f55db8ad` |
| Approval | 17 Des 2026 10:14 · pilihan 1 · "1, publish semua" |
| Manifest | APP-2026-001-JIRA-PUBLISH-MANIFEST.json |
| Prepared via | skill jira-ticket-publisher |

## 1. Ringkasan

| Total | Created | Existing | Skipped | Failed | Conflict | Verified |
|---|---|---|---|---|---|---|
| 15 | 15 | 0 | 0 | 0 | 0 | 15 |

Status run: completed

## 2. Source ID → Jira issue

| Ref | Tipe | Parent | Summary | Hasil | Jira key | Verifikasi |
|---|---|---|---|---|---|---|
| EP-01 | Epic | — | Program Reward | created | RWD-41 | verified |
| ST-01 | Story | RWD-41 | [PM] Discovery, dokumentasi & delivery | created | RWD-42 | verified |
| ST-01-PM1 | Subtask | RWD-42 | [PM] Susun URS | created | RWD-43 | verified |
| ST-01-PM2 | Subtask | RWD-42 | [PM] Susun PRD | created | RWD-44 | verified |
| ST-02 | Story | RWD-41 | [Design] Design & prototype | created | RWD-45 | verified |
| ST-02-DS1 | Subtask | RWD-45 | [Design] UI design | created | RWD-46 | verified |
| ST-03 | Story | RWD-41 | Lihat saldo dan katalog reward | created | RWD-47 | verified |
| ST-03-BE | Subtask | RWD-47 | [BE] Data saldo & katalog | created | RWD-48 | verified |
| ST-03-FEW | Subtask | RWD-47 | [FE Web] Halaman reward | created | RWD-49 | verified |
| ST-03-FEA | Subtask | RWD-47 | [FE App] Halaman reward | created | RWD-50 | verified |
| ST-03-QA | Subtask | RWD-47 | [QA] Uji halaman reward | created | RWD-51 | verified |
| ST-04 | Story | RWD-41 | Tukar poin menjadi voucher | created | RWD-52 | verified_with_warnings |
| ST-04-BE | Subtask | RWD-52 | [BE] Proses penukaran poin | created | RWD-53 | verified |
| ST-04-FEA | Subtask | RWD-52 | [FE App] Alur tukar poin | created | RWD-54 | verified |
| ST-04-QA | Subtask | RWD-52 | [QA] Uji alur tukar poin | created | RWD-55 | verified |

## 3. Link & transisi

| Operasi | Tiket | Hasil |
|---|---|---|
| Link "Blocks" | RWD-47 blocks RWD-52 | created, verified |
| Transisi | — | Tidak ada (tidak disetujui) |

## 4. Error

Tidak ada.

## 5. Warning

| Kode | Tiket | Pesan |
|---|---|---|
| S09 | ST-04 (RWD-52) | AC1 masih memuat `[TBD]` (BR-004) |
| V9 | ST-04 (RWD-52) | Description terbaca dengan format heading berbeda (konversi Jira); isi sama |
| J11 | RWD-43, RWD-44, RWD-46 | Status sumber Done; belum ditransisikan |

## 6. Langkah pemulihan

1. Setelah BR-004 diputuskan, perbarui ST-04 di dokumen tiket → minta update RWD-52 (approval terpisah).
2. Bila subtask PM/Design perlu berstatus Done, minta transisi terpisah.
