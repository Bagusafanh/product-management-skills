# Flow Analysis Guide — dari PRD + prototype ke skenario per flow

Analisis dilakukan **per flow** (alur user end-to-end), bukan per tombol. Hasilnya ditulis di section `## Flow Analysis` dokumen .md dan divalidasi oleh `build_uat_xlsx.py`.

## 1. Tentukan daftar flow

Gabungkan dan samakan nama dari:
| Sumber | Yang diambil |
|---|---|
| PRD §7 User Journey + §7.1 flowchart | Urutan langkah, **titik keputusan** (◇) dan cabangnya |
| PRD §8 PR | Fitur yang dilalui flow |
| Prototype `project.config.json` (flows & scenarios) | Nama flow dan skenario yang sudah dibangun Design (success, error, empty, loading, returning, dll.) |
| HANDBACK §2 layar, §3 entry point & aksi, §4 states, §5 demo | Langkah layar final, label tombol, state yang benar-benar ada |
| TICKETS story fitur | Satu story fitur ≈ satu flow (cek silang) |

Beri ID `FLOW-01`, `FLOW-02`, … mengikuti urutan journey. Flow CMS/admin dipisah dari flow end user.

## 2. Tulis langkah flow

Daftar bernomor: layar (SCR) → aksi (label tombol / ELM) → hasil. Contoh:
1. SCR-03 Detail produk → klik "Beli Langsung"
2. SCR-05 Rincian Pesanan → pilih metode pembayaran → klik "Lanjutkan Pesanan"
3. Payment gateway → bayar
4. SCR-07 Status pesanan

## 3. Turunkan jalur (Paths)

| Kode | Jalur | Type |
|---|---|---|
| `P1` | **Happy path** end-to-end (wajib, satu per flow) | Positive |
| `A1..` | Jalur alternatif yang tetap sukses: cabang keputusan "lain" (belum punya alamat → isi alamat), entry point lain, opsi pembayaran lain | Positive |
| `N1..` | Jalur gagal di tengah flow: setiap cabang keputusan yang berakhir gagal, setiap state `error` di prototype, setiap Edge Case PRD yang memotong flow | Negative |

**Aturan cabang:** setiap titik keputusan di flowchart PRD §7.1 menghasilkan minimal satu jalur per cabang. Setiap skenario di `project.config.json` flow tersebut harus muncul sebagai jalur (atau dijelaskan kenapa tidak diuji).

**Jalur N wajib end-to-end dengan pemulihan:** mulai dari awal flow, gagal di langkah tertentu, lalu uji apa yang terjadi setelahnya (coba lagi / kembali / batal) sampai kondisi akhir yang konsisten. Contoh: *bayar gagal → kembali ke aplikasi → status "Menunggu Pembayaran" → bayar ulang → pesanan berhasil, tidak ada pesanan ganda*.

## 4. Negative Matrix (11 kategori)

Untuk setiap flow, isi tabel 11 kategori dari `negative-scenario-catalog.md` (VAL, BR, STATE, AUTH, DUP, NET, NAV, DATA, PAY, PERM, EXT):
- telusuri **setiap langkah** flow dengan pertanyaan pemicu kategori;
- **Ya** → tulis TC (bisa TC per langkah, bisa jalur N end-to-end) dan cantumkan ID-nya;
- **Tidak** → alasan singkat yang bisa diperiksa.

Satu TC boleh dicantumkan di lebih dari satu kategori bila memang menguji keduanya, tetapi field `Category` TC memakai kategori utamanya.

## 5. TC per langkah vs TC end-to-end

| Jenis | Kapan | Flow field |
|---|---|---|
| End-to-end | Jalur P1, A, N | `FLOW-01 · P1` |
| Per langkah | Variasi validasi/batas di satu layar yang tidak perlu mengulang seluruh flow | `FLOW-01 · langkah 2` |

Keduanya dibutuhkan: end-to-end membuktikan alur utuh dan pemulihan; per langkah membuat variasi negatif efisien diuji.

## 6. Audience

| Audience | Untuk |
|---|---|
| `QA+UAT` | Default. Bisa dijalankan QA dan business user |
| `QA` | Butuh alat/simulasi teknis (putus jaringan, ubah data di DB/CMS bersamaan, sandbox payment gagal, verifikasi tracking) |
| `UAT` | Khusus penilaian bisnis oleh user (jarang) |

## 7. Gap Perilaku

Setiap kali perilaku sebuah skenario **tidak disebut** PRD/prototype, catat di `## Gap Perilaku`: flow/TC, pertanyaan, usulan perilaku (label *usulan*), PIC. TC terkait memakai Expected Result umum + `[cek PM]`.

## 8. Cek kelengkapan per flow

- [ ] 1 jalur P1 (Positive, end-to-end)
- [ ] semua cabang keputusan flowchart punya jalur
- [ ] semua skenario prototype flow ini punya jalur atau alasan
- [ ] 11 kategori terisi Ya (dengan TC) / Tidak (dengan alasan)
- [ ] jalur N punya pemulihan di Expected Result
- [ ] perilaku yang tidak terdokumentasi tercatat di Gap Perilaku
