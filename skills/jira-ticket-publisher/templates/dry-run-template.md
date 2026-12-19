# Dry Run — Publish Jira · <PROJECT-ID>

> **DRY RUN — tidak ada issue yang dibuat atau diubah.**

| Item | Nilai |
|---|---|
| Jira site | <nama> (<url>) |
| Jira project | <KEY> · <nama> · <company/team-managed> |
| Sumber | <file> · <versi> · checksum <8 karakter awal> |
| Status tiket sumber | <Approved / dikonfirmasi user / belum> |
| Epic / Story / Subtask | <a> / <b> / <c> |
| Rencana | CREATE <n> · EXISTS <n> · CONFLICT <n> · SKIP <n> · BLOCKED <n> |
| Validasi | ERROR <n> · WARNING <n> · INFO <n> |
| Plan hash | <hash> |

## Field mapping

| Sumber | Jira | Catatan |
|---|---|---|
| <...> | <...> | <...> |

Strategi role: <...> · Tidak dikirim: assignee, story points, sprint, estimate.

## Hierarki & rencana per tiket

| # | Ref | Tipe Jira | Parent | Summary | Rencana | Jira key (bila EXISTS) | Catatan |
|---|---|---|---|---|---|---|---|
| 1 | EP-01 | Epic | — | <...> | CREATE | — | |
| 2 | ST-01 | Story | EP-01 | <...> | CREATE | — | |
| 3 | ST-01-PM1 | Subtask | ST-01 | <...> | CREATE | — | |

## Operasi lain yang diusulkan

| Operasi | Tiket | Butuh approval terpisah |
|---|---|---|
| Link "Blocks" | ST-04 ← ST-03 | Tidak (bagian plan) |
| Transisi ke <status> | <...> | **Ya** |

## Temuan validasi

| Kode | Tingkat | Tiket | Pesan | Tindakan |
|---|---|---|---|---|
| <...> | <...> | <...> | <...> | <...> |

## Field yang belum terselesaikan

| Tiket | Field | Alasan |
|---|---|---|
| <...> | <...> | <...> |

## Contoh payload (1 tiket per tipe)

```markdown
Summary: <...>
Issue type: <...> · Parent: <ref → key setelah dibuat>
Labels: jtp-<...>, role-<...>
Description:
**Source:** <PROJECT-ID> · <ref> · <file> <versi>
## User Story
...
```
