# Jira Project Discovery (Phase 03)

Ambil semua informasi dari Jira melalui MCP. Yang tidak bisa diambil: catat sebagai keterbatasan dan tanyakan ke user **hanya** yang dibutuhkan untuk lanjut.

| Item | Sumber (kemampuan) | Dipakai untuk | Bila tidak tersedia |
|---|---|---|---|
| Project key, nama, tipe (company-managed / team-managed) | C2 | Konfirmasi target, aturan parent | Tanyakan project key; konfirmasi eksplisit |
| Issue type + level hierarki | C3 | Pemetaan Epic / Story / Subtask | ERROR bila tidak ada tipe level Epic, standar, dan subtask |
| Field wajib per issue type | C3 | Validasi | Tanyakan nilai default yang disetujui; tanpa itu ERROR |
| Custom field (nama, id, tipe, allowed values) | C3 | Acceptance Criteria, referensi sumber, role | Pakai Description/label (WARNING) |
| Components | C3 (allowed values) / C2 | Mapping role | Pakai label role |
| Priorities | C3 (allowed values) | Mapping priority | Kosongkan priority + WARNING |
| Versions (fixVersions) | C3 (allowed values) | Release info | Kosongkan + WARNING; **jangan membuat versi** |
| Labels | Bebas | Identitas sumber, role, project | — |
| Status & transisi | C8 pada issue contoh / setelah create | Transisi yang disetujui | Lewati transisi + WARNING |
| Relasi parent | C3 (field `parent`) | Epic→Story, Story→Subtask | ERROR bila subtask tidak bisa diberi parent |
| Issue link types | C7 / metadata | Dependensi | Tulis di Description + WARNING |

## Menentukan issue type per level

1. Ambil issue type dengan atribut level hierarki bila tersedia:
   - level **1** → Epic-level (nama bisa "Epic" atau nama lain);
   - level **0** → standar (Story, Task, dll.);
   - level **−1** / `subtask: true` → Subtask (nama bisa "Sub-task" atau "Subtask").
2. Bila atribut level tidak ada: cocokkan nama (`Epic`, `Story`, `Sub-task`/`Subtask`) dan minta user mengonfirmasi.
3. Jika project tidak punya "Story" tetapi punya "Task" → usulkan Task untuk Story sumber; user yang memutuskan.
4. **Backend, Frontend Web, Frontend App, QA bukan issue type.** Semuanya Subtask; role dipetakan lewat component/label/custom field/prefix judul (`field-mapping-guide.md` §3).

## Hasil

Isi `templates/jira-project-config.json` (salinan per project) dan tampilkan ringkasannya. Tandai setiap nilai: `discovered` (dari tool) atau `user-provided`.
