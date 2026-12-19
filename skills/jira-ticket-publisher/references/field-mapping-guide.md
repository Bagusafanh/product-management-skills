# Field Mapping Guide (Phase 04)

Mapping bersifat **per project** dan **dinamis**. Konfigurasi Jira tidak pernah diubah; skill hanya memakai field yang sudah ada.

## 1. Mapping default (diusulkan, disetujui user)

| Field sumber (ticket-breakdown-docs) | Tujuan Jira | Catatan |
|---|---|---|
| `Ticket Ref` (EP-01, ST-03, ST-03-BE) | Label identitas `jtp-<project-id>-<ticket-ref>` (huruf kecil) + baris "Source" di Description | Wajib; kunci idempoten. Custom field "external reference" boleh dipakai **tambahan** bila sudah ada di project |
| `Summary` | Summary | Apa adanya, termasuk prefix `[BE]`, `[FE Web]`, `[PM]` |
| `Issue Type` | Issue type hasil discovery per level | `hierarchy-rules.md` |
| `Parent Ref` | `parent` = issue key Jira hasil create/resolve | Tidak pernah ID sumber |
| `User Story` | Description, section "User Story" | |
| `Acceptance Criteria` | Custom field AC bila ada di project; bila tidak → Description section "Acceptance Criteria" | Isi tidak diubah |
| `Description`, `Checklist`, `Notes` | Description, section masing-masing | |
| `Role` | Component (bila nilai cocok ada) → label `role-<role>` → custom field (bila ada) → prefix judul (sudah ada) | Pilih satu strategi per project dan tulis di mapping |
| `Links` (PR/BR/SCR/EV) | Description section "Traceability"; custom field traceability bila ada | |
| `Depends on` | Issue link (tipe "Blocks" atau yang disetujui) bila C7 ada; selain itu Description section "Dependencies" | Link dibuat setelah semua issue ada |
| `Priority` | Priority, bila nama ada di skema project | Tidak ada padanan → kosong + WARNING |
| `Labels` | Labels | Spasi diganti `-` |
| `Status` | **Tidak** diset saat create. Transisi hanya bila disetujui (`publishing-rules.md` §4) | |
| `Platform` | Label `platform-<web|app|cms>` atau Description | |
| Release / fase | fixVersions bila versi sudah ada; selain itu label fase | Tidak membuat versi |
| Assignee, story point, sprint, estimate | **Tidak dikirim** | Kecuali diberikan + disetujui eksplisit |

## 2. Struktur Description

```markdown
**Source:** <PROJECT-ID> · <Ticket Ref> · <file sumber> v<versi>

## User Story
As a ..., I want ..., so that ...

## Acceptance Criteria
- AC1. Given ..., when ..., then ...

## Description
...

## Checklist
- [ ] ...

## Notes
...

## Traceability
PR-003, BR-004, SCR-04

## Dependencies
ST-02 (<JIRA-KEY bila sudah diketahui>)
```

Section kosong tidak ditulis. Teks sumber disalin apa adanya (tanpa diringkas/diperbaiki).

## 3. Strategi role (pilih satu, tulis di mapping)

| Strategi | Syarat | Kelebihan |
|---|---|---|
| Component | Component `Backend`, `Frontend Web`, `Frontend App`, `QA` (atau padanannya) sudah ada | Filter board rapi |
| Label `role-backend` dst. | Selalu bisa | Tidak butuh konfigurasi |
| Custom field (select) | Field sudah ada dan nilai cocok | Sesuai standar organisasi |
| Prefix judul saja | Selalu (sudah ada dari sumber) | Tanpa field tambahan |

Default bila user tidak menentukan: **prefix judul + label role**.

## 4. Output

Tulis `templates/field-mapping-template.json` yang terisi dan tabel mapping di dry run. Mapping adalah bagian dari plan hash; mengubahnya membatalkan approval.
