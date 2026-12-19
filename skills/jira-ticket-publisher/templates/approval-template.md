# Approval Gate — Publish Jira

**Scope approval**
- Sumber: <file> · <versi> · checksum <...>
- Target: <site url> · project **<KEY>**
- Mapping: <ringkas: issue type per level, strategi role, AC → field>
- Tiket: CREATE <n> · EXISTS (dipakai sebagai parent) <n> · dikeluarkan <n>
- Operasi: create <n> issue, link <n>, transisi **tidak** (kecuali disetujui terpisah)
- Plan hash: `<hash>`

Tidak termasuk: update issue existing, assignee, sprint, story point, estimate.

```
✅ Pilih salah satu:
  1️⃣ Approve dan publish semua tiket yang lolos validasi (<n> tiket)
  2️⃣ Approve dan publish tiket terpilih — sebutkan Ticket Ref
  3️⃣ Revisi mapping field
  4️⃣ Selesaikan error validasi dulu
  5️⃣ Batalkan publish
```

*Bila sumber, mapping, project, atau daftar tiket berubah setelah ini, approval gugur dan dry run baru akan dibuat.*
