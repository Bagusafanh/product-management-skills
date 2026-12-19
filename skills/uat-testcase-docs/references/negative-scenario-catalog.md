# Negative Scenario Catalog — 11 kategori wajib ditinjau per flow

Setiap flow **wajib** meninjau ke-11 kategori di Negative Matrix. Untuk setiap kategori pilih:
- **Ya** → minimal 1 TC Negative dengan `Category` = kode kategori;
- **Tidak** → tulis alasan singkat yang bisa diperiksa (misalnya "flow tidak punya input teks").

Tujuannya: skenario negatif tidak bergantung pada ingatan penulis. Kategori yang dilewati selalu terlihat beserta alasannya.

Cara memakai: telusuri **setiap langkah** flow (layar + aksi), lalu tanyakan pertanyaan pemicu di setiap kategori. Sumber jawaban: PRD (§9 BR, §9.1 status, §11 Edge Cases, data, akses & role, §7.2/§14 sistem & vendor lain, kebutuhan non-fungsional) dan prototype (`scan_prototype.py`: field + validasi, pesan error, state, skenario di `project.config.json`).

---

## VAL · Validasi input

**Pemicu:** ada field input, pilihan, upload, atau form di flow.
**Skenario (pilih yang relevan per field):**
- field wajib dikosongkan;
- format salah (email, nomor HP, NPWP/NIK, tanggal, angka);
- panjang di bawah minimum / di atas maksimum (`minlength`/`maxlength`/BR);
- karakter khusus, emoji, spasi di awal/akhir, hanya spasi;
- nilai di luar rentang (`min`/`max`, kuantitas 0 atau negatif);
- upload file tipe/ukuran tidak sesuai.
**Expected:** pesan validasi tampil di field terkait, data **tidak** tersimpan/terkirim, input lain **tidak** hilang.
**Priority:** High bila field wajib di flow transaksi/akun; selainnya Medium.

## BR · Business rule & batas

**Pemicu:** ada BR bernilai (limit, minimum, kuota, masa berlaku, eligibility per role/tier/segmen).
**Skenario:**
- nilai **tepat di batas** (Positive) dan **batas + 1 / −1** (Negative);
- kuota/limit harian atau per user sudah habis;
- user tidak eligible (role, tier, wilayah, umur akun);
- promo/voucher/reward kedaluwarsa atau belum mulai.
**Expected:** aksi ditolak dengan alasan yang dimengerti user; nilai (poin/saldo/kuota) **tidak** berubah.
**Priority:** High.

## STATE · Status & perubahan data

**Pemicu:** ada status objek (pesanan, komplain, approval, stok, aktif/nonaktif) atau data yang bisa berubah antara dua langkah.
**Skenario:**
- aksi dilakukan saat status tidak sesuai (misalnya komplain pada pesanan yang belum diterima / setelah batas waktu);
- item berubah setelah dipilih: stok habis, produk nonaktif, harga/poin berubah, voucher dicabut saat checkout;
- data dihapus/diubah admin saat user sedang melihatnya;
- transisi status yang tidak diizinkan (dari State Diagram PRD §9.1).
**Expected:** user diberi informasi perubahan, diminta memperbarui pilihan; transaksi **tidak** diproses dengan data lama.
**Priority:** High bila menyangkut uang/poin/stok; Medium lainnya.

## AUTH · Sesi & hak akses

**Pemicu:** flow butuh login, ada role/tier berbeda, ada CMS/admin, atau halaman bisa dibuka lewat link langsung.
**Skenario:**
- membuka langkah flow tanpa login (lewat link/deep link/bookmark);
- sesi habis di tengah flow lalu menekan aksi;
- role user diubah/akun dinonaktifkan saat sedang login;
- user dengan role lain mencoba membuka menu/fitur yang bukan haknya;
- admin CMS tanpa hak akses mencoba mengubah data.
**Expected:** diarahkan ke login atau ditolak dengan pesan; setelah login kembali ke langkah semula bila PRD menyebutkan; data **tidak** bocor/berubah.
**Priority:** High.

## DUP · Duplikasi & double submit

**Pemicu:** ada aksi yang membuat/mengubah data (submit, bayar, tukar, klaim, kirim).
**Skenario:**
- tombol aksi ditekan dua kali cepat;
- kembali (back) setelah submit berhasil lalu submit lagi;
- refresh / buka ulang halaman konfirmasi atau pembayaran;
- aksi yang sama dari dua perangkat bersamaan;
- klaim reward/voucher sekali-pakai untuk kedua kalinya.
**Expected:** hanya **satu** transaksi/data tercatat; poin/saldo **tidak** terpotong dua kali; user melihat status terakhir yang benar.
**Priority:** High untuk uang/poin; Medium lainnya.

## NET · Jaringan & error sistem

**Pemicu:** flow memanggil server (hampir selalu). Lihat juga state `error`/`loading` di prototype.
**Skenario:**
- koneksi putus saat memuat halaman / saat submit;
- respons lambat (loading lama) lalu user menekan tombol lagi;
- server error saat menyimpan;
- data gagal dimuat sebagian (list tampil, detail gagal).
**Expected:** pesan gagal yang jelas + cara mencoba lagi; data yang sudah diisi **tidak** hilang; tidak ada transaksi setengah jadi.
**Priority:** Medium (High bila di langkah pembayaran/penukaran).
**Audience:** biasanya `QA` (perlu simulasi jaringan).

## NAV · Interupsi & navigasi

**Pemicu:** flow multi-langkah, ada form panjang, pembayaran, atau perpindahan ke aplikasi/halaman lain.
**Skenario:**
- menekan back / menutup halaman di tengah flow;
- aplikasi ditutup (kill) atau berpindah aplikasi lalu kembali;
- membatalkan di halaman pihak ketiga (payment gateway) lalu kembali ke aplikasi;
- membuka ulang flow yang ditinggalkan (apakah draft/keranjang tersimpan sesuai PRD).
**Expected:** user kembali ke kondisi yang konsisten (sesuai PRD); tidak ada data ganda/hilang; status transaksi jelas.
**Priority:** Medium (High untuk pembayaran).

## DATA · Data kosong & ekstrem

**Pemicu:** ada list, saldo, riwayat, pencarian, atau teks dinamis.
**Skenario:**
- list kosong (belum ada riwayat/produk/hasil pencarian) → empty state;
- saldo/poin nol;
- data sangat banyak (scroll/pagination);
- teks sangat panjang (nama produk/alamat) dan karakter khusus pada data yang ditampilkan;
- gambar gagal dimuat.
**Expected:** empty state/placeholder sesuai desain; layout tidak rusak; tidak ada error.
**Catatan:** empty state yang memang dirancang boleh berupa TC Positive; kondisi ekstrem/rusak berupa Negative.
**Priority:** Medium/Low.

## PAY · Uang, poin & voucher

**Pemicu:** ada pembayaran, potongan poin, saldo, voucher, refund, komisi.
**Skenario:**
- saldo/poin tidak cukup; tepat sama dengan total; kombinasi poin + cash (pembulatan);
- voucher tidak memenuhi syarat (minimum belanja, kategori, kedaluwarsa, sudah dipakai);
- pembayaran gagal / dibatalkan / kedaluwarsa (pending terlalu lama);
- refund/pengembalian poin setelah pembatalan.
**Expected:** total yang dibayar dan poin yang terpotong **tepat**; saat gagal tidak ada potongan; saat batal poin/uang kembali sesuai PRD.
**Priority:** High.

## PERM · Izin perangkat

**Pemicu:** fitur memakai kamera, galeri, lokasi, notifikasi, kontak, atau biometrik.
**Skenario:** izin ditolak; izin ditolak permanen lalu fitur dibuka lagi; izin dicabut dari pengaturan.
**Expected:** penjelasan + jalan alternatif/arah ke pengaturan; aplikasi tidak crash.
**Priority:** Medium.

## EXT · Integrasi pihak ketiga

**Pemicu:** PRD §7.2 / §14 menyebut vendor/sistem lain (payment gateway, OTP/SMS, ekspedisi, loyalty engine, sistem lain).
**Skenario:**
- layanan pihak ketiga tidak merespons/gagal;
- callback/status dari pihak ketiga terlambat atau tidak datang;
- data dari pihak ketiga tidak sesuai (resi tidak ditemukan, OTP salah/kedaluwarsa).
**Expected:** status transaksi tetap jelas (pending/gagal), user diberi informasi, tidak ada data ganda saat status datang terlambat.
**Priority:** High bila memengaruhi uang/poin/akun.
**Audience:** sering `QA` (perlu simulasi di environment dev/sandbox).

---

## Recovery (berlaku untuk semua kategori)

Setiap TC Negative di langkah yang mengubah data **wajib** memuat di Expected Result:
1. apa yang **tidak** terjadi (data tidak tersimpan, poin tidak berkurang, pesanan tidak dibuat);
2. bagaimana user **pulih** (pesan + coba lagi / kembali ke langkah sebelumnya), bila relevan.

## Perilaku belum terdokumentasi → Gap Perilaku

Bila kategori **berlaku** tetapi PRD/prototype **tidak menyebut** perilakunya (misalnya "apa yang terjadi bila voucher kedaluwarsa saat checkout?"):
- tetap buat TC dengan Expected Result umum yang aman + `[cek PM]`;
- catat di section **Gap Perilaku** (pertanyaan + usulan perilaku) untuk diputuskan PM sebelum testing.

Gap Perilaku adalah salah satu hasil paling berharga skill ini: requirement yang hilang ditemukan sebelum development selesai.
