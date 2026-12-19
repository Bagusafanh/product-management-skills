# Project Summary — Program Reward Poin

> Ringkasan untuk sistem project intake organisasi. Sumber: APP-2026-001-URS v0.2 · APP-2026-001-PRD v0.2. Dibuat: 12 Desember 2026.
> Salin isi setiap field apa adanya. Bagian bertanda [TBD] perlu dilengkapi sebelum submit.

## 1. Initiative Name
Program Reward Poin

## 2. Objective Summary
Memungkinkan member TokoContoh melihat saldo poin dan menukarnya menjadi voucher belanja langsung di aplikasi, agar poin menjadi alasan untuk kembali berbelanja. Target: repeat purchase 30 hari naik dari 18% menjadi 24% dalam 6 bulan setelah rilis, dan 15% member aktif menukar poin dalam 3 bulan.

## 3. Current Condition / Problem
Member sudah mengumpulkan poin dari transaksi, tetapi saldo hanya dikirim lewat email bulanan dan tidak ada cara memakainya di aplikasi. Survei November 2026 menunjukkan 62% member tidak tahu nilai poinnya, repeat purchase 30 hari tertahan di 18%, dan CS menerima sekitar 340 pertanyaan soal poin per bulan.

## 4. Expected Deliverables
- Kartu saldo poin di Home aplikasi (iOS dan Android) dan web m-site
- Katalog reward dan halaman detail reward
- Fitur tukar poin menjadi voucher belanja
- Halaman Voucher Saya dan riwayat penukaran
- Pengaturan reward lewat CMS Promo yang sudah ada
Rilis bertahap: pilot 10% member selama 2 minggu, lalu semua member.

## 5. Expected Benefits
Bisnis:
- Repeat purchase 30 hari naik dari 18% menjadi 24%
- Pertanyaan CS soal poin turun dari 340 menjadi maksimal 200 per bulan
User:
- Selalu tahu saldo poin dan bisa memakainya kapan saja
- Mendapat voucher belanja tanpa menunggu kampanye

## 6. Strategic Alignment
Mendukung OKR 2027 "Retensi pelanggan": meningkatkan pembelian ulang member aplikasi. (Jawaban PM, contoh.)

## 7. Technical Requirement (ringkas)
- Platform: aplikasi mobile iOS dan Android, web m-site
- Sistem/produk terlibat & integrasi: Loyalty Engine (saldo dan pemotongan poin), Promo Engine (penerbitan voucher), CMS Promo (pengaturan reward)
- Data & keamanan: memakai data akun dan poin member yang sudah ada; tidak ada data pribadi baru
- Dokumen teknis lanjutan: SRS diperlukan — integrasi lintas sistem untuk poin dan voucher
- Catatan: 3 pertanyaan teknis masih menunggu jawaban Engineering
