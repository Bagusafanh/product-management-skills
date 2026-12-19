# TICKETS Template (ikuti persis)

Nama file: `product-docs/<PROJECT-ID>-TICKETS_v<versi>.md`, contoh `product-docs/APP-2026-XXX-TICKETS_v0.1.md`. Project ID **sama** dengan URS/PRD.

## Aturan format (dibaca oleh `build_tickets.py`)

- Tiket ditulis sebagai heading dengan pola persis: `<level> <TIPE> · <ID> · <Judul>`
  - `## EPIC · EP-01 · <judul>`
  - `### STORY · ST-01 · <judul>`
  - `#### SUBTASK · ST-01-BE · <judul>`
  - Pemisah adalah ` · ` (spasi, titik tengah, spasi). Parent ditentukan dari heading tiket di atasnya.
- Field ditulis sebagai bullet `- **<Nama>:** <isi>` tepat di bawah heading. Field yang dikenali: `Role`, `Priority`, `Status`, `Labels`, `Links`, `Depends on`, `Platform`.
- Blok `**User Story:**`, `**Acceptance Criteria:**`, `**Description:**`, `**Checklist:**`, `**Notes:**` diikuti teks/bullet di bawahnya.
- AC ditulis sebagai bullet bernomor `- AC1. Given …, when …, then ….`
- Bagian di luar tiket (Ringkasan, Konvensi, Coverage, Open Questions) memakai heading `## <judul>` tanpa pola tiket dan diabaikan saat ekspor tiket.
- ID subtask: `<ID story>-<kode>` dengan kode `BE`, `FEW`, `FEA`, `QA`, `PM<n>`, `DS<n>` (tambahkan angka bila lebih dari satu, misalnya `BE2`).

````markdown
# Tickets — <Project Name>

| Field | Value |
|---|---|
| Document ID | <PROJECT-ID>-TICKETS |
| Project ID | <PROJECT-ID> |
| Version | v0.1 |
| Status | Draft |
| Date | <DD Bulan YYYY> |
| Source PRD | <PRD ID> <versi> |
| Source HANDBACK | <PROJECT-ID>-PROTOTYPE-HANDBACK (tanggal) / Tidak ada |
| Source Tracking Plan | <PROJECT-ID>-TRACKING-PLAN <versi> / Tidak ada |
| Release scope | <MVP / Fase x> |
| Platform | <Web / App / Web + App / + CMS> |
| Prepared via | skill ticket-breakdown-docs |

## Ringkasan

| Item | Jumlah |
|---|---|
| Epic | 1 |
| Story | <n> (PM 1 · Design 1 · Fitur <x> · lainnya <y>) |
| Subtask | <n> (PM <a> · Design <b> · BE <c> · FE Web <d> · FE App <e> · QA <f>) |
| PR Coverage | <x>/<y> Must/Should ter-cover · Deferred <z> |
| Open questions | <n> |

## Konvensi

- Definition of Done per role: <dari writing-rules.md §5, disesuaikan PM>
- Label: <project-slug>, role, fase
- Estimasi, assignee, dan sprint diisi saat grooming / sprint planning.

## EPIC · EP-01 · <Project Name>

- **Priority:** High
- **Status:** To Do
- **Labels:** <project-slug> <fase>
- **Links:** <PRD ID>, <URS ID>

**Description:**
<Ringkasan tujuan dari PRD §1/§3, scope rilis, success metric utama, link dokumen (URS, PRD, prototype, tracking plan).>

### STORY · ST-01 · [PM] Discovery, dokumentasi & delivery

- **Role:** PM
- **Priority:** Medium
- **Status:** To Do
- **Labels:** <project-slug> pm

**Description:**
Aktivitas Product Manager sepanjang SDLC inisiatif ini.

#### SUBTASK · ST-01-PM1 · [PM] Susun URS

- **Role:** PM
- **Status:** Done
- **Links:** <URS ID>

**Description:**
<Output / DoD dari standard-activities.md>

### STORY · ST-02 · [Design] Design & prototype

- **Role:** Design
- **Priority:** Medium
- **Status:** To Do

#### SUBTASK · ST-02-DS1 · [Design] UI design

- **Role:** Design
- **Status:** Done

### STORY · ST-03 · <Judul story fitur>

- **Priority:** <High/Medium/Low>
- **Status:** To Do
- **Labels:** <project-slug> <fase>
- **Platform:** <Web, App>
- **Links:** <PR-xxx, BR-xxx, SCR-xx>
- **Depends on:** <ST-xx / eksternal / —>

**User Story:**
As a <user group>, I want <kemampuan>, so that <manfaat>.

**Acceptance Criteria:**
- AC1. Given <...>, when <...>, then <...>.
- AC2. Given <...>, when <...>, then <...>.

**Notes:**
<Konteks flow, link prototype, alasan bila tanpa BE, nilai [TBD].>

#### SUBTASK · ST-03-BE · [BE] <pekerjaan>

- **Role:** Backend
- **Links:** <BR-xxx, PRD §7.2>

**Description:**
<Kebutuhan data/logika, integrasi, error case.>

**Checklist:**
- [ ] <...>

#### SUBTASK · ST-03-FEW · [FE Web] <pekerjaan>

- **Role:** Frontend Web
- **Links:** <SCR-xx, ELM-xx, EV-xx>

**Description:**
<Layar, interaksi utama, states, integrasi, tracking.>

#### SUBTASK · ST-03-FEA · [FE App] <pekerjaan>

- **Role:** Frontend App
- **Links:** <SCR-xx, ELM-xx, EV-xx>

#### SUBTASK · ST-03-QA · [QA] <pekerjaan>

- **Role:** QA
- **Links:** <AC1–ACn, EV-xx>

**Description:**
<Skenario per AC, platform/device, regresi, verifikasi tracking.>

## PR Coverage

| PR-ID | Fitur | Priority | Story | Status |
|---|---|---|---|---|
| PR-001 | <...> | <Must/Should/Could> | <ST-xx> | <Covered / Deferred (alasan)> |

## Open Questions

| # | Pertanyaan | Terkait | PIC |
|---|---|---|---|
| 1 | <termasuk semua [TBD] dan DF yang belum diputuskan> | <ST/PR/BR/DF> | <PM / Eng / Design> |

## Version History

| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| v0.1 | <DD Bulan YYYY> | Draft awal dari PRD <versi> | <PM> |
````
