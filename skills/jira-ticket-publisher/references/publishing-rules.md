# Publishing Rules (Phase 09)

## 1. Prasyarat

- Approval valid untuk plan hash saat ini.
- Manifest dibuat/dibuka **sebelum** write pertama (`run` baru dengan status `in_progress`).

## 2. Urutan

1. **Epic:** `CREATE` → buat; `EXISTS` → pakai key.
2. **Story:** sama, dengan `parent` = key Epic.
3. **Subtask:** sama, dengan `parent` = key Story.
4. **Link dependensi** yang disetujui (setelah semua issue punya key).
5. **Transisi** yang disetujui terpisah.
6. **Verifikasi** (Phase 10).

Proses satu tiket per operasi. Setelah **setiap** operasi write, perbarui manifest (`ref → jira_key`, `action`, waktu, respons ringkas).

## 3. Isi create

- Field sesuai mapping yang disetujui; tambah label `source_key` + label lain dari mapping.
- Tidak mengirim status, assignee, sprint, story point, estimate.
- Issue key **hanya** dari respons create yang berhasil. Respons tanpa key → perlakukan sebagai ambigu (`error-handling.md` §2).

## 4. Transisi status

Hanya bila user menyetujui secara terpisah, per tiket atau per kelompok (misalnya "subtask PM berstatus Done di sumber → transisi ke Done"):
1. Ambil transisi yang tersedia untuk issue (C8).
2. Transisi tujuan tidak tersedia dari status sekarang → lewati + WARNING (jangan memaksa lewat transisi lain).
3. Jangan mengubah workflow.

## 5. Partial failure

- Parent gagal → semua child-nya `SKIPPED_PARENT_FAILED` (tidak dicoba).
- Kegagalan satu tiket tidak menghentikan cabang lain yang independen.
- Error izin (403/forbidden) pada create pertama → hentikan seluruh run (kemungkinan berlaku untuk semua), laporkan.
- Di akhir run, manifest berstatus `partial` bila ada failed/skipped; report memuat langkah pemulihan (RESUME).

## 6. RESUME

1. Baca manifest + sumber. Checksum sumber berubah → approval baru (plan baru).
2. Untuk setiap `ref` di manifest dengan `jira_key`: baca issue (C6) untuk memastikan masih ada.
3. Untuk tiket `failed`/`pending`/`skipped`: jalankan duplicate check lagi (bisa saja sudah tercipta saat respons ambigu).
4. Buat dry run untuk sisa tiket → approval → lanjutkan urutan §2.
