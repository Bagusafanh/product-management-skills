# Contoh Partial Failure & RESUME

> **SIMULASI.** Semua respons tool, issue key, dan pesan error di bawah adalah fiktif untuk menunjukkan perilaku yang benar.

## 1. Kejadian saat PUBLISH (run 20261217-140000)

| Urutan | Ref | Operasi | Respons tool (simulasi) | Tindakan skill |
|---|---|---|---|---|
| 1 | EP-01 | create Epic | sukses, key RWD-60 | manifest: created |
| 2 | ST-01 | create Story | sukses, key RWD-61 | created |
| 3 | ST-02 | create Story | sukses, key RWD-62 | created |
| 4 | ST-03 | create Story | **error: field "Team" wajib** | failed; child ST-03-* → `skipped_parent_failed` (tidak dicoba) |
| 5 | ST-04 | create Story | **timeout, tanpa key** | ambigu → cari label `jtp-app-2026-001-st-04` → **1 hasil RWD-63** → `created_ambiguous_resolved`, tidak di-retry |
| 6 | ST-01-PM1 … ST-02-DS1 | create Subtask | sukses RWD-64 … RWD-66 | created |
| 7 | ST-04-BE … ST-04-QA | create Subtask | sukses RWD-67 … RWD-69 | created (parent RWD-63) |
| 8 | link ST-03 → ST-04 | link | dilewati | ST-03 tidak ada → WARNING |

Hasil: created 10 (termasuk 1 ambigu yang terselesaikan) · failed 1 · skipped 4 · status run **partial**.

Field "Team" tidak terdeteksi sebagai wajib saat discovery karena metadata tidak menandainya. Ini dicatat di report sebagai keterbatasan discovery.

## 2. Pesan ke user (ringkas)

```
Publish selesai sebagian (partial).
✅ 10 issue dibuat dan terverifikasi (RWD-60 … RWD-69)
❌ ST-03 gagal: Jira mewajibkan field "Team"
⏭️ 4 subtask ST-03 dilewati karena parent gagal
⚠️ Link ST-03 → ST-04 belum dibuat
Langkah pemulihan: tentukan nilai field "Team" (harus nilai yang sudah ada di Jira),
lalu jalankan RESUME. Issue yang sudah dibuat tidak akan dibuat ulang.
```

## 3. RESUME (run 20261217-143000)

1. Manifest dibaca; checksum sumber sama (`1474bcbb`).
2. Baca ulang RWD-60 … RWD-69 → semua masih ada (EXISTS).
3. Duplicate check ulang untuk ST-03 dan child-nya → 0 hasil → CREATE.
4. Mapping diperbarui: `Team = "Squad Reward"` (nilai yang sudah ada) → **mapping berubah → dry run + approval baru** (plan hash baru).
5. User memilih 1 → ST-03 (RWD-70), 4 subtask (RWD-71 … RWD-74), link RWD-70 blocks RWD-63.
6. Verifikasi → 15/15 verified. Status manifest: completed.

## 4. Yang **tidak** dilakukan skill

- Tidak me-retry ST-04 secara buta (bisa menghasilkan duplikat).
- Tidak mencoba create subtask ST-03 dengan parent lain.
- Tidak mengisi field "Team" dengan tebakan.
- Tidak menghapus issue yang sudah dibuat untuk "mengulang dari awal".
