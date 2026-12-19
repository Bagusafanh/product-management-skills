# Validation Rules (Phase 01 & 05)

Tingkat: **ERROR** = publish berhenti untuk tiket terkait · **WARNING** = perlu ditinjau user · **INFO** = catatan.

## 1. Validasi sumber (Phase 01)

| Kode | Cek | Tingkat |
|---|---|---|
| S01 | Sumber terbaca dan bertipe .md / .csv / .xlsx / data terstruktur | ERROR |
| S02 | Setiap tiket punya `ref`, `type`, `summary` | ERROR |
| S03 | `ref` unik di dokumen | ERROR |
| S04 | `parent_ref` ada di dokumen (atau parent existing yang disebut user) | ERROR |
| S05 | Story di bawah Epic; Subtask di bawah Story | ERROR |
| S06 | Ada tepat 1 Epic | WARNING bila >1; ERROR bila 0 dan tidak ada Epic existing |
| S07 | Beberapa versi/format dengan isi berbeda | ERROR sampai user memilih |
| S08 | Status dokumen bukan Approved / belum dikonfirmasi user | WARNING |
| S09 | Ada `[TBD]` / `[cek PM]` di summary, AC, atau description | WARNING (daftar per tiket) |
| S10 | Summary > 255 karakter | ERROR |
| S11 | `depends_on` merujuk ref yang tidak ada | WARNING |
| S12 | ID subtask diawali ID parent-nya (konvensi `ST-03-BE` di bawah `ST-03`) | ERROR — mencegah subtask menempel ke Story yang salah saat heading hilang |

## 2. Validasi terhadap Jira (Phase 05)

| Kode | Cek | Tingkat |
|---|---|---|
| J01 | Kemampuan MCP wajib tersedia (`mcp-integration-guide.md` §2) | ERROR |
| J02 | Project target dikonfirmasi user | ERROR |
| J03 | Issue type untuk setiap level ada | ERROR |
| J04 | Semua field wajib per issue type punya nilai | ERROR |
| J05 | Nilai field cocok dengan allowed values (priority, component, versi, select) | ERROR bila field wajib; WARNING bila opsional (dikosongkan) |
| J06 | Field di mapping ada di project | WARNING (dipindah ke Description) |
| J07 | Pencarian duplikat berhasil untuk setiap tiket `CREATE` | ERROR bila gagal |
| J08 | Duplikat ditemukan (label sumber) | INFO → status `EXISTS` |
| J09 | Kemungkinan duplikat (judul mirip tanpa label sumber) | WARNING → `CONFLICT`, butuh keputusan |
| J10 | Parent existing yang disebut user: ada, project sama, level benar | ERROR |
| J11 | Transisi yang diminta tersedia dari status awal | WARNING (transisi dilewati) |
| J12 | Link dependensi bisa dibuat (C7 + tipe link) | WARNING |
| J13 | Indikasi izin kurang (metadata create kosong / operasi uji ditolak) | ERROR |
| J14 | Assignee/sprint/story point/estimate ada di sumber tanpa approval | WARNING (tidak dikirim) |

## 3. Penyajian

Tampilkan tabel `Kode · Tingkat · Tiket · Pesan · Tindakan yang disarankan`. Jumlahkan per tingkat. Selama ada ERROR pada tiket dalam scope, PUBLISH tidak boleh berjalan; user bisa memperbaiki sumber/mapping atau mengeluarkan tiket itu dari scope (beserta child-nya).
