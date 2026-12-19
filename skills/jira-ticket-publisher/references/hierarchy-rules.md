# Hierarchy Rules

## 1. Model tiket ternormalisasi

Setiap tiket sumber dinormalisasi menjadi:

| Field | Wajib | Asal (.md / .csv / .xlsx ticket-breakdown-docs) |
|---|---|---|
| `ref` | Ya | Heading `EPIC · EP-01 ·` / kolom `Ticket Ref` |
| `type` | Ya | `Epic` / `Story` / `Sub-task` |
| `parent_ref` | Story & Subtask | Nesting heading / kolom `Parent Ref` |
| `summary` | Ya | Judul heading / `Summary` |
| `user_story`, `acceptance_criteria`, `description`, `checklist`, `notes` | Sesuai tipe | Blok .md / kolom `Description`, `Acceptance Criteria` |
| `role`, `priority`, `status`, `labels`, `platform`, `links`, `depends_on` | Bila ada | Field bullet .md / kolom dengan nama sama |

CSV/XLSX hanya punya satu kolom `Description` (gabungan); simpan apa adanya, jangan dipecah dengan tebakan.

## 2. Struktur yang didukung

```text
EPIC — Project / Initiative
├── STORY — [PM] ...            └── SUBTASK — PM activities
├── STORY — [Design] ...        └── SUBTASK — Design activities
└── STORY — Feature / User Flow
    ├── SUBTASK — [BE] ...
    ├── SUBTASK — [FE Web] ...
    ├── SUBTASK — [FE App] ...
    └── SUBTASK — [QA] ...
```

## 3. Aturan

1. Hierarki sumber dipertahankan apa adanya; skill tidak memindah, menggabung, atau memecah tiket.
2. Urutan create: semua Epic → semua Story → semua Subtask (Story harus sudah punya key sebelum subtask-nya dibuat).
3. `parent` selalu issue key Jira dari hasil create/resolve.
4. **Parent yang sudah ada** (Epic/Story existing) boleh dipakai bila user menyebutkan key-nya secara eksplisit. Verifikasi dulu lewat baca issue: project sama, issue type level benar.
5. Subtask hanya boleh di bawah issue level standar; Story hanya di bawah issue level Epic.
6. Tipe Jira per level berasal dari discovery; nama tipe sumber (`Sub-task`) dipetakan ke nama tipe project (`Subtask`, dll.).
7. Role (BE/FE/QA/PM/Design) tidak pernah menjadi issue type.
8. Satu dokumen = satu Epic (standar ticket-breakdown-docs). Lebih dari satu Epic → WARNING, minta konfirmasi.
