# Scenario Derivation Guide — dari dokumen workflow ke test case

> Kerangka utama ada di `flow-analysis-guide.md` (jalur per flow) dan `negative-scenario-catalog.md` (11 kategori Negative). Panduan ini melengkapi: dari dokumen mana setiap jenis skenario diambil.

Urutan menurunkan skenario mengikuti alur skill: **PRD → HANDBACK → TICKETS → TRACKING-PLAN**.

## 1. Feature (kolom B)

- Satu **Feature** = satu kelompok perilaku yang dikenal user, biasanya satu flow dari PRD §7 / satu story fitur di TICKETS (misalnya *Home*, *Product Detail*, *Add To Cart*, *Checkout Product*, *History*, *Complain*, *Status Complain*).
- Urutkan Feature mengikuti urutan user journey (masuk → lihat → aksi utama → riwayat/status → after-sales).
- Fitur CMS/admin dibuat di **sheet terpisah** bila diuji oleh user yang berbeda (admin), atau sebagai Feature tersendiri `[CMS] ...` bila satu sheet.

## 2. Sumber → skenario

| Sumber | Skenario yang dihasilkan | Type |
|---|---|---|
| **PRD §8 PR** (fitur) | ≥ 1 TC jalur utama per PR | Positive |
| **PRD §12 Acceptance Criteria** (Given-When-Then) | 1 TC per AC: Given → Test Data/langkah awal, When → Test Steps, Then → Expected Result | Sesuai AC |
| **PRD §9 Business Rules** bernilai batas (limit, minimum, kuota, masa berlaku) | TC tepat di batas (Positive) + TC melewati batas (Negative) | Positive + Negative |
| **PRD §9.1 State Diagram** / status | 1 TC per status yang terlihat user (misalnya Pesanan Disiapkan, Dikirim, Tiba, Dibatalkan) | Positive |
| **PRD §11 Edge Cases** | 1 TC per edge case dengan perlakuan yang sudah diputuskan | Negative |
| **PRD §6 Scope Out** | Tidak dibuat TC (catat di working file bila perlu konfirmasi) | — |
| **PRD — data, akses & role** (role, akses CMS) | TC akses sesuai role (Positive) + akses ditolak untuk role lain / belum login (Negative) | Positive + Negative |
| **PRD — kebutuhan non-fungsional (bila ada)** | TC hanya bila bisa diamati user tanpa alat khusus (misalnya audit trail tampil di CMS). Target performa teknis tidak dibuat TC UAT | Positive |
| **HANDBACK §3 entry point** (navbar, menu, banner, deep link) | 1 TC per entry point menuju fitur | Positive |
| **HANDBACK §3 tombol/aksi utama** | Dipakai sebagai langkah dan label di Test Steps | — |
| **HANDBACK §4 States** (sukses, gagal, kosong, batas, loading) | Gagal/batas → Negative; kosong → Positive ("menampilkan empty state") | Sesuai state |
| **HANDBACK §5 Demo Scenarios** | TC end-to-end lintas layar bila belum tercakup | Positive |
| **HANDBACK Design Findings** (disetujui) | Ikut diuji sesuai flow final | Sesuai |
| **TICKETS** story & AC | Cek silang: setiap story fitur punya ≥ 1 TC; Story ID masuk Ref | — |
| **Kode prototype** (`scan_prototype.py`) | Field + `required`/`maxlength`/`pattern` → VAL; pesan limit/kedaluwarsa → BR; state `error`/`offline` → NET; skenario `project.config.json` → jalur flow; API kamera/lokasi → PERM | Sesuai temuan |
| **TRACKING-PLAN** event P1 | Feature `Tracking (QA)`: 1 TC per event P1 (atau per kelompok event satu layar), Note IT "verifikasi di GTM Preview / GA4 DebugView" | Positive |

## 3. Variasi yang wajib dipisah

Buat TC terpisah untuk setiap variasi yang hasilnya berbeda bagi user:
- **entry point** berbeda (navbar vs menu vs halaman lain);
- **kondisi login** (before login vs login);
- **cara bayar / opsi** (cash, poin, poin + cash, voucher transaksi, voucher ongkir);
- **status** (setiap status pesanan/komplain);
- **role** (setiap role yang aksesnya berbeda).

## 4. Negative yang hampir selalu relevan

Pilih hanya yang sesuai fitur dan ada dasarnya di PRD/HANDBACK:
- input wajib kosong / format salah (form);
- saldo/poin/kuota tidak cukup;
- melewati limit (BR);
- item tidak tersedia / habis / kedaluwarsa;
- aksi ditolak karena status tidak sesuai (misalnya komplain setelah batas waktu);
- akses tanpa login atau dengan role yang tidak berhak;
- gangguan koneksi / gagal memuat (state gagal dari HANDBACK).

Kalau dasar perilakunya belum ada di PRD (misalnya pesan error belum ditentukan), tetap buat TC dengan Expected Result umum ("muncul pesan gagal dan data tidak tersimpan") dan tandai `[cek PM]`.

## 5. Prioritas

| Priority | Aturan |
|---|---|
| High | PR Must, jalur uang/poin/transaksi, keamanan/akses, AC utama |
| Medium | PR Should, variasi tambahan, status sekunder, tracking P1 |
| Low | PR Could, tampilan/kenyamanan, tracking P2–P3 |
