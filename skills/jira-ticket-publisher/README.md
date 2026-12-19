# jira-ticket-publisher

Skill untuk mempublish tiket yang sudah disetujui dari `ticket-breakdown-docs` (Epic → Story → Subtask) langsung ke Jira lewat **Atlassian MCP** yang sudah terhubung, dengan dry run, approval eksplisit, pencegahan duplikat, verifikasi, laporan, dan manifest untuk resume.

## Isi paket

```text
jira-ticket-publisher/
├── SKILL.md                  aktivasi, aturan wajib, workflow, mode
├── README.md                 dokumen ini
├── references/               12 panduan rinci (dibaca sesuai fase)
├── templates/                konfigurasi project, mapping, dry run, approval, manifest, report
├── examples/                 contoh input + contoh output (SIMULASI)
├── tests/                    25 skenario uji + acceptance checklist
└── scripts/normalize_tickets.py   OPSIONAL: baca sumber, validasi, plan hash
```

## Prasyarat

1. **Atlassian MCP terhubung dan terautentikasi** di lingkungan yang dipakai, dengan kemampuan minimal: daftar site, daftar project, metadata issue type/field, pencarian issue (JQL atau setara), create issue (dengan parent), dan baca issue.
2. Akun Jira yang dipakai punya izin **Browse** dan **Create issues** (dan izin subtask) di project tujuan.
3. Project Jira sudah memiliki issue type level Epic, standar (Story/Task), dan Subtask.
4. Dokumen tiket dari `ticket-breakdown-docs` (.md disarankan; .csv/.xlsx didukung) yang sudah disetujui.
5. Opsional: Python 3 (+ `openpyxl` untuk .xlsx) bila ingin memakai script validasi lokal.

## Instalasi

| Platform | Cara |
|---|---|
| **Claude** | Unggah `jira-ticket-publisher.skill` (atau ZIP sumber) lewat **Customize → Skills → + → Create skill → Upload a skill**. Hubungkan Atlassian connector di percakapan/proyek yang dipakai. Skill tersedia di perangkat lain yang login dengan akun yang sama; connector perlu tersambung di sana juga |
| **ChatGPT** | Pasang sesuai mekanisme skill/instruksi kustom yang tersedia di workspace Anda. Pastikan connector Atlassian di workspace mendukung aksi **tulis**; bila hanya baca, skill berhenti di DRY_RUN |
| **OpenAI Codex** | Letakkan folder skill sesuai konfigurasi skill/instruksi Codex Anda dan konfigurasikan server MCP Atlassian di klien. Shell tersedia sehingga script opsional bisa dipakai |

Memasang skill di satu platform/workspace **tidak** membuatnya otomatis tersedia di platform, workspace, atau percakapan lain. Bila sebuah platform tidak mendukung format Agent Skill, isi `SKILL.md` dapat dipakai sebagai instruksi kustom dan file `references/` dilampirkan sebagai pengetahuan.

## Integrasi ke Product Management Skills

Urutan workflow menjadi:

```text
1 urs-writer-docs → 2 prd-writer-docs → 3 handover-design-prototype → 4 prototype-starter
→ 5 check-prototype-review → 6 tracking-plan-docs → 7 ticket-breakdown-docs
→ 9 jira-ticket-publisher → (development) → 8 uat-testcase-docs
```

> Penomoran: nomor 8 dipakai `uat-testcase-docs`, sehingga skill ini **nomor 9**. Posisi alurnya langsung setelah `ticket-breakdown-docs`.

- **Tidak ada perubahan pada skill lain.** Skill ini membaca format output `ticket-breakdown-docs` apa adanya (heading `EPIC · EP-01 ·`, field `Role/Priority/Status/Labels/Links/Depends on/Platform`, blok User Story / Acceptance Criteria / Description / Checklist / Notes; kolom CSV/XLSX `Ticket Ref`, `Parent Ref`, `Issue Type`, …).
- Report dan manifest disimpan di folder dokumen tiket (default `product-docs/`).
- Langkah berikutnya yang disarankan (opsional, butuh persetujuan): menambah kalimat "lanjutkan dengan `jira-ticket-publisher`" pada pesan penutup `ticket-breakdown-docs`.

## Cara pakai singkat

```text
"Publish tiket APP-2026-001-TICKETS_v0.2.md ke Jira project RWD"
→ DISCOVERY → VALIDATE → DRY_RUN (preview) → Approval (pilih 1–5) → PUBLISH → VERIFY → report
```

Perintah lain: "dry run publish …", "validasi mapping Jira …", "lanjutkan publish yang gagal" (RESUME), "verifikasi tiket yang sudah dipublish" (VERIFY).

## Kompatibilitas

| Aspek | Claude | ChatGPT | Codex |
|---|---|---|---|
| Workflow percakapan (tanpa script) | Ya | Ya | Ya |
| Script opsional | Bila ada shell/eksekusi kode | Bila ada eksekusi kode | Ya |
| Menyimpan report/manifest sebagai file | Bila ada akses file | Terbatas; tampilkan di chat | Ya |
| Tool Atlassian MCP | Nama & kemampuan ditemukan saat runtime | Sama | Sama |
| Superpowers | Opsional | Opsional | Opsional |

## Batasan yang diketahui

1. **Kemampuan MCP berbeda-beda.** Beberapa connector tidak menyediakan pembuatan issue link atau transisi; skill akan melewati operasi itu dengan WARNING. Tanpa pencarian issue, publish tidak bisa berjalan (anti-duplikat).
2. **Field wajib tersembunyi.** Beberapa konfigurasi Jira (validator workflow, field context) baru menolak saat create; kegagalan ditangani sebagai partial failure + RESUME.
3. **Format Description.** Konversi markdown → format Jira bisa mengubah tampilan (heading/bullet); verifikasi menandainya `verified_with_warnings`, bukan gagal.
4. **Identitas sumber berbasis label.** Bila label `jtp-…` dihapus manual dari issue, issue itu tidak lagi dikenali sebagai hasil publish; manifest tetap menjadi cadangan.
5. **Update issue existing** tidak termasuk perilaku default dan selalu butuh approval terpisah.
6. Belum diuji terhadap Jira nyata oleh pembuat paket ini; skenario Jira di `tests/` bertanda **SIMULASI**. Jalankan `tests/acceptance-checklist.md` di project sandbox sebelum produksi.
7. Instalasi per platform/workspace; tidak ada sinkronisasi otomatis lintas platform.
