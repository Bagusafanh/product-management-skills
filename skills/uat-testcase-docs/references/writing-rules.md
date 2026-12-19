# Writing Rules — test case UAT

Gaya mengikuti format UAT yang umum dipakai tim QA (contoh: UAT aplikasi e-commerce).

## 1. ID

- Format `TC-<KODE>-<NNN>`, contoh `TC-APP-001`. Kode per sheet/aplikasi, 2–4 huruf kapital.
- Nomor **berurutan tanpa lompatan** di dalam satu sheet, mengikuti urutan Feature.
- Revisi: TC yang dihapus tidak dipakai ulang nomornya; TC baru ditambah di akhir Feature dengan nomor berikutnya, lalu nomor dirapikan hanya bila dokumen belum pernah dipakai testing.

## 2. Scenario (kolom C)

- Satu kalimat pendek, sudut pandang user, menyebut perilaku dan kondisi pembeda.
- Positive: `User berhasil <aksi> (<kondisi>)` atau `User <aksi> dari <entry point>`.
- Negative: `User gagal <aksi> karena <penyebab>` / `User tidak dapat <aksi> saat <kondisi>`.
- Contoh: *User mengakses Product Detail (before Login)*, *User berhasil checkout produk dan melakukan pembayaran dengan Poin + Cash*, *User gagal menukar poin karena saldo poin tidak cukup*.

## 3. Type (kolom D) dan Priority (kolom E)

- Type: `Positive` atau `Negative` (persis, sesuai dropdown).
- Priority: `High`, `Medium`, atau `Low` (aturan di `scenario-derivation-guide.md` §5).

## 3b. Category, Flow, Audience (sheet Traceability)

| Field | Isi |
|---|---|
| Category | Wajib untuk Negative: `VAL`, `BR`, `STATE`, `AUTH`, `DUP`, `NET`, `NAV`, `DATA`, `PAY`, `PERM`, `EXT` (lihat `negative-scenario-catalog.md`). Opsional untuk Positive |
| Flow | `FLOW-01 · P1` / `FLOW-01 · A2` / `FLOW-01 · N1` untuk TC end-to-end; `FLOW-01 · langkah 3` untuk TC per langkah |
| Audience | `QA+UAT` (default), `QA` (butuh simulasi teknis), `UAT` |

## 4. Test Steps (kolom F)

- Bernomor `1.`, `2.`, … satu aksi per langkah.
- Langkah 1 = posisi/prasyarat awal: *User login aplikasi*, *User berada di halaman Rincian Pesanan*.
- Sebut label UI persis dalam tanda kutip: klik button "Lanjutkan Pesanan".
- Percabangan ditulis eksplisit dalam kurung: *User diarahkan ke halaman Alamat Pengiriman (jika belum punya alamat)*.
- Batasan environment ditulis di kurung atau Note IT: *(di dev hanya dummy)*.
- Maksimal ±8 langkah; lebih dari itu → pecah TC atau mulai dari halaman yang lebih dekat.

## 5. Test Data (kolom G)

- Kondisi data, satu per baris: *Valid Account*, *Valid Address*, *Sudah ada riwayat belanja*, *Not Login*, *Saldo poin lebih kecil dari total transaksi*.
- **Dilarang**: password, OTP, nomor HP, email, NIK, nomor kartu asli. Akun uji dibagikan terpisah oleh QA.
- Nilai dari BR ditulis dengan rujukan: *Saldo poin = batas minimum (BR-003)*.

## 6. Expected Result (kolom H)

- Bernomor, setiap poin bisa diamati (tampil, berubah, tersimpan, diarahkan, muncul pesan).
- Untuk flow utama tambahkan: *Tidak ada error saat <aksi>*.
- Negative: sebut apa yang **tidak** terjadi (*pesanan tidak dibuat*, *poin tidak berkurang*) **dan** cara user pulih (*muncul pesan gagal dan user bisa mencoba lagi*).
- Jalur gagal end-to-end (N): Expected Result mencakup kondisi akhir setelah pemulihan (*setelah bayar ulang, hanya 1 pesanan tercatat*).
- Nilai belum final → rujuk BR + `[cek PM]`.

## 7. Kolom hasil

Actual Result, Actual Documentation, Tested Date, Status, Tester, Note: **kosong**. Status diisi tester dengan `Okay` / `Not Okay` (dropdown). Note IT: kosong, kecuali catatan environment yang sudah diketahui sebelum testing.

## 8. Ref (hanya sheet Traceability)

Daftar ID sumber dipisah koma: `PR-003, AC PR-003, BR-004, EC-2, SCR-04, ELM-04-02, ST-04-02, EV-05, ST-03` (ST = Story ID dari TICKETS; state HANDBACK ditulis `STATE-04-02` agar tidak tertukar).

## 9. Summary

| Field | Isi |
|---|---|
| Date | Tanggal UAT (DD Bulan YYYY) / `[TBD]` |
| Place | Lokasi UAT / `[TBD]` |
| Record | Kosong (diisi saat UAT) |
| Feature | Nama inisiatif / aplikasi |
| Scope Feature | Ringkasan scope, misalnya "Semua fitur MVP sesuai PRD v0.2" |
| Last Test Date | Kosong (diisi setelah testing terakhir) |

Rekap angka di Summary dihitung otomatis oleh formula; jangan diisi manual. Blok *Tested & Approved by* berisi baris kosong (Name, Role, Sign Off, Date).
