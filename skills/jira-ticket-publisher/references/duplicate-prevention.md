# Duplicate Prevention (Phase 06)

## 1. Identitas sumber stabil

```
source_key = jtp-<project-id>-<ticket-ref>      (huruf kecil, spasi → "-")
contoh     = jtp-app-2026-001-st-03-be
```

- Dipasang sebagai **label** di setiap issue yang dibuat, dan ditulis di baris pertama Description (`**Source:** ...`).
- Scoped ke **initiative (Project ID) + target Jira project**: label yang sama di project Jira lain tidak dianggap duplikat.
- Judul **tidak pernah** dipakai sebagai identitas.

## 2. Urutan cek per tiket

1. **Manifest sebelumnya** (`<PROJECT-ID>-JIRA-PUBLISH-MANIFEST.json`) untuk project Jira yang sama: ada `jira_key` untuk `ref` ini?
   - Ada → baca issue (C6). Masih ada dan label sumber cocok → `EXISTS`. Tidak ditemukan → WARNING (mungkin dihapus/dipindah) → `CONFLICT`.
2. **Cari di Jira** (C4): `project = <KEY> AND labels = "<source_key>"`.
   - 1 hasil → `EXISTS` (pakai key itu, termasuk sebagai parent).
   - >1 hasil → `CONFLICT` (duplikat sudah terjadi sebelumnya; jangan memilih sendiri).
   - 0 hasil → lanjut ke 3.
3. **Cek kemungkinan duplikat manual** (opsional, bila C4 mendukung pencarian teks): judul sama persis di project + Epic yang sama tanpa label sumber → `CONFLICT` (WARNING).
4. Tidak ada temuan → `CREATE`.
5. Pencarian gagal/timeout → tiket tidak boleh `CREATE` → `BLOCKED` (ERROR J07).

## 3. Aksi untuk temuan

| Status | Aksi default | Aksi lain (butuh keputusan user) |
|---|---|---|
| `EXISTS` | Skip create; pakai key sebagai parent | Update isi issue → **approval terpisah**, operasi `UPDATE` tampil di dry run |
| `CONFLICT` | Tidak dibuat; laporkan | Pilih salah satu key sebagai pemetaan; atau buat baru (user menulis eksplisit) |
| `BLOCKED` | Tidak dibuat | Ulang pencarian setelah masalah koneksi selesai |

Tidak pernah membuat duplikat otomatis. Tidak pernah mengubah issue existing di perilaku default.
