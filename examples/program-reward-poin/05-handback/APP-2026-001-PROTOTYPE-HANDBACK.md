# Prototype Handback — Program Reward Poin

| Field | Value |
|---|---|
| Document ID | APP-2026-001-PROTOTYPE-HANDBACK |
| Project ID | APP-2026-001 |
| Prototype Link | [TBD: link prototype] — jalankan lokal: `npm run dev` di `04-prototype/reward-poin-prototype` |
| Prototype Version | v1.1.0 (changelog 10 Desember 2026) |
| Source HANDOVER | APP-2026-001-HANDOVER (6 Desember 2026) |
| Source PRD | APP-2026-001-PRD v0.1 |
| Designer | Designer (contoh) |
| Date | 11 Desember 2026 |
| Mode | A — Prototype + HANDOVER |
| Prepared via | skill check-prototype-review |

## 1. Ringkasan

| Item | Jumlah |
|---|---|
| Layar | 6 (Sesuai 5 · Diubah 1 · Baru in-scope 0 · Baru perlu keputusan PM 0 · Tidak dibuat 0) |
| Interaksi (ELM) | 13 |
| State (ST) | 9 |
| Demo berjalan | 6/6 |
| Flow change (in-scope) — info | 1 |
| Perlu keputusan PM | 1 |
| Item `[cek PM]` | 2 |

**Perlu perhatian PM:**
1. DF-01: konfirmasi tukar kini bottom sheet di Detail Reward → selaraskan flowchart PRD dan tracking.
2. DF-02: usulan pengingat voucher H-3 menunggu keputusan (di luar scope MVP).
3. BR-002 batas harian masih dummy `3*`.

## 2. Final Screen Inventory

| SCR-ID | Layar | Platform | Status vs HANDOVER | Catatan / DF |
|---|---|---|---|---|
| SCR-01 | Home (kartu poin) | App | Sesuai | |
| SCR-02 | Katalog Reward | App | Sesuai | Reward stok 0 tampil "Habis" dan tidak bisa dipilih |
| SCR-03 | Detail Reward | App | Diubah (design) | Memuat konfirmasi tukar sebagai bottom sheet (DF-01) |
| SCR-04 | Konfirmasi Tukar | App | Diubah (design) | Digabung ke SCR-03 sebagai bottom sheet (DF-01) |
| SCR-05 | Voucher Berhasil | App | Sesuai | |
| SCR-06 | Voucher Saya | App | Sesuai | Status Aktif / Dipakai / Kedaluwarsa |

## 3. Interaction Inventory

| ELM-ID | SCR | Jenis | Label (persis) | Aksi → Hasil | Kondisi | PR / BR | DEMO |
|---|---|---|---|---|---|---|---|
| ELM-01-01 | SCR-01 | Button | "Tukar Poin" | Tap → SCR-02 | selalu | PR-001, PR-002 | DEMO-01…05 |
| ELM-01-02 | SCR-01 | Link | "Voucher Saya →" | Tap → SCR-06 | selalu | PR-004 | DEMO-06 |
| ELM-02-01 | SCR-02 | Button | "←" (Kembali) | Tap → SCR-01 | selalu | — | |
| ELM-02-02 | SCR-02 | List item | "<nama reward>" | Tap → SCR-03 | bila stok > 0 (BR-005) | PR-002, BR-005 | DEMO-01…05 |
| ELM-03-01 | SCR-03 | Button | "←" (Kembali) | Tap → SCR-02 | selalu | — | |
| ELM-03-02 | SCR-03 | Button | "Tukar Poin" | Tap → buka bottom sheet konfirmasi | bila poin cukup; bila kurang tampil nonaktif "Poin kurang <n>" | PR-003, BR-004 | DEMO-01…05 |
| ELM-03-03 | SCR-03 | Button | "Batal" | Tap → tutup bottom sheet | sheet terbuka | PR-003 | |
| ELM-03-04 | SCR-03 | Button | "Tukar Sekarang" | Tap → loading → SCR-05 atau state gagal; tombol nonaktif selama proses | sheet terbuka | PR-003, BR-001, BR-002, BR-005 | DEMO-01, 03, 04, 05 |
| ELM-03-05 | SCR-03 | Button | "Coba Lagi" | Tap → proses ulang penukaran | setelah gagal jaringan/sistem | PR-003, BR-001 | DEMO-05 |
| ELM-03-06 | SCR-03 | Button | "Pilih reward lain" / "Tutup" | Tap → SCR-02 (stok habis) / tutup sheet (batas harian) | setelah state gagal | BR-005, BR-002 | DEMO-03, DEMO-04 |
| ELM-05-01 | SCR-05 | Button | "Lihat Voucher Saya" | Tap → SCR-06 | selalu | PR-004 | DEMO-01 |
| ELM-05-02 | SCR-05 | Link | "Kembali ke Home" | Tap → SCR-01 (saldo terbaru) | selalu | PR-001 | DEMO-01 |
| ELM-06-01 | SCR-06 | Button | "Lihat Katalog" | Tap → SCR-02 | bila belum ada voucher | PR-004 | DEMO-06 |

## 4. States

| ST-ID | SCR | State | Pemicu | Tampilan ringkas | PR / BR |
|---|---|---|---|---|---|
| ST-02-01 | SCR-02 | Batas | Stok reward 0 | Badge "Habis", item nonaktif | BR-005 |
| ST-03-01 | SCR-03 | Disabled | Saldo < harga reward | Tombol "Poin kurang 7.000" + "Kumpulkan poin dari belanja…" | PR-003, BR-004 |
| ST-03-02 | SCR-03 | Loading | Tukar Sekarang ditekan | Progress bar, tombol nonaktif | PR-003 |
| ST-03-03 | SCR-03 | Gagal | Stok habis saat konfirmasi | "Reward sudah habis. Poin kamu tidak berkurang." | BR-005, BR-001 |
| ST-03-04 | SCR-03 | Batas | Sudah 3* penukaran hari ini | "Kamu sudah menukar 3* kali hari ini. Coba lagi besok." + catatan `*contoh, final [TBD] BR-002` | BR-002 |
| ST-03-05 | SCR-03 | Gagal | Gagal jaringan/sistem | "Gagal menukar poin. Periksa koneksi lalu coba lagi. Poin kamu tidak berkurang." + tombol "Coba Lagi" | PR-003, BR-001 |
| ST-05-01 | SCR-05 | Sukses | Voucher terbit | Kode voucher, masa berlaku 30 hari, sisa poin | PR-003, BR-001, BR-003 |
| ST-06-01 | SCR-06 | Kosong | Belum pernah menukar | "Belum ada voucher. Tukar poinmu jadi voucher belanja." + "Lihat Katalog" | PR-004 |
| ST-06-02 | SCR-06 | Sukses | Ada voucher | Daftar dengan badge Aktif / Dipakai / Kedaluwarsa | PR-004, BR-003 |

## 5. Demo Coverage

| DEMO-ID | Status | Catatan |
|---|---|---|
| DEMO-01 | Berjalan | Saldo 12.500* → tukar 10.000* → sisa 2.500*; 1 voucher di Voucher Saya |
| DEMO-02 | Berjalan | Tombol "Poin kurang 7.000" nonaktif |
| DEMO-03 | Berjalan | Pesan habis; kembali ke katalog, saldo tetap, reward jadi "Habis" |
| DEMO-04 | Berjalan | Pesan batas harian dengan label dummy |
| DEMO-05 | Berjalan | Gagal pertama → "Coba Lagi" berhasil; tidak ada voucher ganda |
| DEMO-06 | Berjalan | Empty state Voucher Saya |

*Semua demo dijalankan otomatis di browser (16 cek lulus, 11 Desember 2026).*

## 6. Change Log (Flow Changes & Design Findings)

*Sinkron dengan HANDOVER Section 10. `Flow change (in-scope)` = info untuk menyelaraskan PRD & tracking (tanpa persetujuan). `Perlu keputusan PM` = menunggu keputusan.*

| DF-ID | Tipe | Perubahan / temuan | Dampak ke (SCR/PR/BR/Flow) | Ditampilkan di prototype? | Status |
|---|---|---|---|---|---|
| DF-01 | Flow change (in-scope) | Konfirmasi tukar menjadi bottom sheet di Detail Reward; member tidak berpindah layar | SCR-04 → SCR-03; PRD flow 7.1; tracking (tidak ada page view konfirmasi) | Ya | Info |
| DF-02 | Perlu keputusan PM | Pengingat push "voucher akan kedaluwarsa" H-3 | PR-004 (fitur baru, di luar MVP) | Tidak (dicatat saja) | Usulan → PM |

## 7. Dummy Values

| BR-ID | Nilai dummy di prototype | Layar | Berlabel `*`? |
|---|---|---|---|
| BR-002 | 3* penukaran per hari | SCR-03 (state batas) | Ya |
| BR-004 | 5.000* / 10.000* / 20.000* / 6.000* poin | SCR-02, SCR-03 | Ya |
| BR-006 | Saldo 12.500* (atau 3.000* di DEMO-02) | SCR-01, SCR-02, SCR-03, SCR-05 | Ya |
| — | Kode voucher RWD-9F3K7* dan lainnya | SCR-05, SCR-06 | Ya |

## 8. Kontrol Demo

| Kontrol | Ada? | Catatan |
|---|---|---|
| Mode Spec | Ya | Tombol "Mode Spec" di setiap layar menampilkan SCR/PR/BR/DF |
| Panduan Demo (+ "Belum diputuskan") | Ya | Sidebar prototype-starter: 2 flow, 7 skenario; deskripsi proyek memuat "Belum diputuskan: BR-002" |
| Reset Demo | Ya | Tombol Reset di sidebar; data dan stok kembali ke awal |

## 9. Not Built / Known Gaps

| # | Item | Alasan |
|---|---|---|
| 1 | PR-005 Bagikan voucher | Scope Out (fase 2) |
| 2 | Pengingat voucher kedaluwarsa (DF-02) | Menunggu keputusan PM |
| 3 | Integrasi Loyalty Engine & Promo Engine | Disimulasikan |

## 10. Catatan untuk PM

| # | Pertanyaan / catatan | Terkait |
|---|---|---|
| 1 | Nilai batas harian BR-002 masih dummy 3* | ST-03-04 |
| 2 | Keputusan DF-02 (pengingat H-3) | DF-02 |
| 3 | [cek PM] Copy pesan gagal "Penukaran belum berhasil" sudah sesuai tone brand? | ST-03-03, ST-03-04 |
| 4 | [cek PM] Apakah saldo terbaru perlu ditampilkan di bottom sheet setelah gagal? | ST-03-03 |
