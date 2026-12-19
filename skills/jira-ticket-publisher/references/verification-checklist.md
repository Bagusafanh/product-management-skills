# Verification Checklist (Phase 10 & mode VERIFY)

Untuk setiap issue yang di-create atau di-resolve (`EXISTS`), baca ulang lewat C6 lalu cek:

| # | Cek | Lolos bila |
|---|---|---|
| V1 | Issue ada | Baca berhasil |
| V2 | Key | Sama dengan manifest |
| V3 | Project | Project key target |
| V4 | Issue type | Sesuai mapping level |
| V5 | Summary | Sama persis dengan sumber |
| V6 | Parent | Key parent = key yang dipetakan dari `parent_ref` |
| V7 | Label sumber | `source_key` ada |
| V8 | Field wajib | Terisi |
| V9 | Description | Memuat baris Source + section yang dikirim (bandingkan teks setelah normalisasi spasi/format) |
| V10 | Acceptance Criteria | Ada di custom field atau section Description sesuai mapping; jumlah AC sama |
| V11 | Link dependensi | Ada (bila dibuat) |
| V12 | Status | Sesuai transisi yang disetujui (bila ada); selain itu status awal workflow |

Hasil per issue: `verified` (semua lolos) · `verified_with_warnings` (hanya perbedaan format teks) · `not_verified` (ada cek gagal, sebutkan) · `unreadable` (baca gagal).

**Jangan** menandai `verified` tanpa baca-ulang yang berhasil. Ketidaksesuaian tidak diperbaiki otomatis; usulkan perbaikan dan minta approval bila perlu update.

## Sebelum menyatakan selesai

- [ ] Jumlah issue di manifest = jumlah tiket dalam scope.
- [ ] Setiap `created` punya key dari respons tool.
- [ ] Setiap issue punya status verifikasi.
- [ ] Report + manifest tersimpan (atau ditampilkan di chat).
- [ ] Langkah pemulihan ditulis untuk setiap failed/skipped/conflict.
