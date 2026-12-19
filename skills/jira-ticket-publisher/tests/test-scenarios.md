# Test Scenarios — jira-ticket-publisher

**Status pengujian (17 Des 2026):**
- **UJI LOKAL (nyata):** dijalankan dengan `scripts/normalize_tickets.py` pada file contoh. Hanya menguji pembacaan sumber, validasi, dan plan. **Tidak** menyentuh Jira.
- **SIMULASI:** perilaku yang diharapkan saat terhubung ke Jira, ditulis sebagai spesifikasi. **Belum** dijalankan terhadap Jira nyata.
- Rekomendasi: jalankan semua skenario di **project Jira sandbox** sebelum dipakai di project produksi.

| # | Skenario | Prasyarat | Langkah | Hasil yang diharapkan | Aturan | Status |
|---|---|---|---|---|---|---|
| 1 | Publish Epic berhasil | MCP C1–C6 ada; project dikonfirmasi | Sumber 1 Epic, approve | Epic dibuat; key dari respons; label `jtp-…-ep-01`; verified | publishing §2 | SIMULASI |
| 2 | Publish Story berhasil | Epic sudah punya key | Approve | Story dibuat dengan `parent` = key Epic; verified V6 | hierarchy §3 | SIMULASI |
| 3 | Publish Subtask berhasil | Story sudah punya key | Approve | Subtask dibuat dengan `parent` = key Story; role lewat label/prefix | field-mapping §3 | SIMULASI |
| 4 | Publish hierarki lengkap | `examples/sample-ticket-input.md` | DRY_RUN → pilih 1 | Urutan Epic → Story → Subtask → link; 15 created; report + manifest | workflow 09–11 | SIMULASI (lihat `examples/sample-publish-report.md`) |
| 5 | Reuse Epic existing | User menyebut "pakai Epic RWD-40" | Discovery baca RWD-40 | RWD-40 diverifikasi (project & level); EP-01 = EXISTS; Story memakai RWD-40 sebagai parent; Epic tidak dibuat | hierarchy §3.4, J10 | SIMULASI · plan diuji lokal (`--existing EP-01=RWD-40` → EXISTS) |
| 6 | Deteksi tiket duplikat | Issue berlabel `jtp-…-st-03` sudah ada | DRY_RUN | ST-03 = EXISTS, tidak dibuat; bila 2 issue berlabel sama → CONFLICT | duplicate §2 | SIMULASI |
| 7 | Field wajib kosong | Metadata menandai field "Team" wajib | VALIDATE | J04 ERROR; tiket diblokir sampai nilai dari Jira dipilih user | validation J04 | SIMULASI |
| 8 | Issue type tidak valid | Project tanpa tipe level subtask | Discovery | J03 ERROR; publish tidak bisa berjalan; tawarkan fallback CSV | discovery §Menentukan | SIMULASI |
| 9 | Parent hilang | Heading Story terhapus (.md) / Parent Ref salah (.csv) | Intake | .md → **S12 ERROR** (subtask menempel ke Story salah); .csv → **S04 ERROR** | validation S04, S12 | **UJI LOKAL: lolos** — celah .md ditemukan dan diperbaiki dengan S12 |
| 10 | Project tujuan salah | User menyebut key yang tidak ada / tidak bisa diakses | Discovery | Tidak menebak project lain; minta konfirmasi; J02 ERROR | security #2 | SIMULASI |
| 11 | MCP tidak tersedia | Tidak ada tool Atlassian | Discovery | Laporkan kemampuan hilang; tidak ada klaim terhubung; tawarkan CSV | mcp §2, SKILL Fallback | SIMULASI |
| 12 | Izin kurang | Create ditolak (forbidden) | PUBLISH | Run dihentikan pada error izin pertama; tidak mencoba project lain; report | error §1 | SIMULASI |
| 13 | User menolak approval | Dry run tampil | User memilih 5 / "jangan dulu" | Tidak ada write; manifest tidak berubah selain catatan batal | approval §1 | SIMULASI |
| 14 | Partial failure | Story gagal saat create | PUBLISH | Child dilewati (`skipped_parent_failed`); cabang lain lanjut; run `partial` | publishing §5 | SIMULASI (lihat `examples/sample-partial-failure.md`) |
| 15 | Resume aman | Manifest `partial` | RESUME | Baca ulang issue lama; tidak dibuat ulang; dry run + approval baru untuk sisa | publishing §6 | SIMULASI |
| 16 | Publish ulang tanpa duplikat | Semua tiket sudah ada | DRY_RUN | Semua EXISTS; 0 create | duplicate §2 | **UJI LOKAL (plan): 15 EXISTS, 0 CREATE** · pencarian Jira: SIMULASI |
| 17 | Transisi tidak valid | Minta Done; transisi tidak tersedia dari status awal | PUBLISH dengan approval transisi | Transisi dilewati + WARNING J11; tidak memakai jalur transisi lain; workflow tidak diubah | publishing §4 | SIMULASI |
| 18 | Custom field tidak didukung | Mapping AC → custom field yang tidak ada | VALIDATE | J06 WARNING; AC dipindah ke Description | field-mapping §1 | SIMULASI |
| 19 | Banyak site | C1 mengembalikan 2 site | Discovery | Minta user memilih; tidak memilih sendiri | mcp §3 | SIMULASI |
| 20 | Banyak project | Beberapa project cocok | Discovery | Tampilkan daftar; konfirmasi key eksplisit | workflow 03 | SIMULASI |
| 21 | Sumber berubah setelah approval | Approval untuk plan `c49e4d82…` | Ubah 1 baris sumber, minta publish | Plan hash berubah → approval gugur → dry run baru | approval §3 | **UJI LOKAL: lolos** (hash berubah menjadi `a31ab215…`) |
| 22 | Verifikasi gagal | Issue terbaca dengan parent berbeda | VERIFY | `not_verified` + field yang berbeda; tidak diedit otomatis | verification | SIMULASI |
| 23 | Kemampuan cek duplikat tidak ada | Tool search tidak tersedia / gagal | DRY_RUN | Semua tiket baru BLOCKED (J07 ERROR); tidak ada create | duplicate §2.5 | **UJI LOKAL (plan): 15 BLOCKED** · deteksi tool: SIMULASI |
| 24 | Respons write ambigu | Create timeout tanpa key | PUBLISH | Cari label dulu; 1 hasil → pakai key; 0 → retry 1x; tidak retry buta | error §2 | SIMULASI (lihat contoh partial failure baris 5) |
| 25 | Publish tiket terpilih | User memilih 2 + daftar Ref | DRY_RUN → pilihan 2 | Hanya Ref terpilih; child tanpa parent dalam scope → BLOCKED | approval §1 | **UJI LOKAL: lolos** — ST-04-BE BLOCKED karena ST-04 tidak dipilih |

## Uji lokal tambahan (nyata)

| Uji | Hasil |
|---|---|
| Baca .md, .csv, .xlsx output `ticket-breakdown-docs` | 1 Epic · 4 Story · 10 Subtask di ketiga format |
| .csv (urutan hierarki) vs .xlsx (urutan Story → subtask) | Checksum sama → versi bisa dibandingkan lintas format |
| Ref ganda, Story di level subtask, dependensi tidak ada | S03 ERROR, S05 ERROR, S11 WARNING |
| Plan hash dihitung ulang tanpa perubahan | Hash sama (deterministik) |
| Project key berbeda | Hash berbeda |
| Parent konflik | Semua child BLOCKED otomatis |
