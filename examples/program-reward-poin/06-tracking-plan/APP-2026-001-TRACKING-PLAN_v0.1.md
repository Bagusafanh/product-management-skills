# Tracking Plan — Program Reward Poin

| Field | Value |
|---|---|
| Document ID | APP-2026-001-TRACKING-PLAN |
| Project ID | APP-2026-001 |
| Version | v0.1 |
| Status | Draft |
| Date | 13 Desember 2026 |
| Source HANDBACK | APP-2026-001-PROTOTYPE-HANDBACK (11 Desember 2026) |
| Source PRD | APP-2026-001-PRD v0.2 |
| Prototype Link | [TBD] |
| Platform | Web (m-site) + App |
| GA4 Measurement ID | [TBD] |
| GTM Container ID | [TBD] |
| Owner | PM (contoh) |
| Prepared via | skill tracking-plan-docs |

## 1. Ringkasan

| Item | Jumlah |
|---|---|
| Event total | 6 (Recommended 3 · Custom 2 · Auto 1) |
| Prioritas | P1 4 · P2 2 · P3 0 |
| Parameter | 10 (custom dimension perlu didaftarkan: 4) |
| Metric Coverage | Covered 3 · Partial 0 · Gap 0 · Di luar GA4 3 dari 6 metrik |
| ELM/ST tidak di-track | 13 |
| Open questions | 2 |

**Perlu perhatian:**
1. App memakai Firebase SDK dengan nama event & parameter yang sama; Konfigurasi GTM (§9) hanya untuk Web.
2. Repeat purchase, pemakaian voucher, dan budget voucher diukur dari sistem transaksi/Promo Engine, bukan GA4.
3. Konfirmasi tukar berupa bottom sheet (DF-01), jadi tidak ada page view; diganti event `reward_redeem_started`.

## 2. Metric Coverage

| Metrik | Jenis | Rumus | Event | Dimensi | Sumber data | Status | Catatan |
|---|---|---|---|---|---|---|---|
| Repeat purchase rate 30 hari | Lagging | Member dengan ≥ 2 transaksi dalam 30 hari ÷ member bertransaksi | — | — | Di luar GA4 | Di luar GA4 | Data transaksi sistem order |
| % member aktif yang menukar poin | Lagging | Users EV-05 ÷ active users | EV-05 | — | GA4 | Covered | Active users dari GA4 (auto) |
| Conversion katalog → penukaran | Leading | Users EV-05 ÷ users EV-02 | EV-02, EV-05 | reward_id | GA4 | Covered | |
| % voucher dipakai sebelum kedaluwarsa | Leading | Voucher dipakai ÷ voucher terbit | — | — | Di luar GA4 | Di luar GA4 | Data Promo Engine |
| Tingkat gagal penukaran | Guardrail | Count EV-06 (error_type = network) ÷ count EV-04 | EV-04, EV-06 | error_type | GA4 | Covered | Gagal karena stok/batas dipantau terpisah |
| Total nilai voucher per bulan | Guardrail | Σ nilai voucher terbit | — | — | Di luar GA4 | Di luar GA4 | Data Promo Engine / Finance |

## 3. Event Catalog

| Event ID | Event | Jenis | Trigger (kapan dikirim) | Parameter | Sumber | Metrik | Prioritas | Catatan |
|---|---|---|---|---|---|---|---|---|
| EV-01 | page_view | Auto | Setiap pindah halaman (Web); screen_view otomatis di App | page_location, page_title | SCR-01, SCR-02, SCR-03, SCR-05, SCR-06 | Funnel | P1 | Web SPA: history change di enhanced measurement |
| EV-02 | view_item_list | Recommended | Katalog Reward tampil dan data reward termuat | item_list_id, item_list_name, items | SCR-02 | Conversion katalog → penukaran | P1 | |
| EV-03 | select_item | Recommended | Member memilih reward di katalog | item_list_id, items, points_sufficient | ELM-02-02 | Diagnostik funnel | P2 | points_sufficient membedakan DEMO-02 |
| EV-04 | reward_redeem_started | Custom | Bottom sheet konfirmasi terbuka | reward_id, points_required | ELM-03-02 | Tingkat gagal (penyebut) | P2 | Pengganti page view konfirmasi (DF-01) |
| EV-05 | spend_virtual_currency | Recommended | Respons sukses: voucher terbit dan poin terpotong | virtual_currency_name, value, item_name | ST-05-01, ELM-03-04 | % member menukar, conversion | P1 | Kirim setelah sukses, bukan saat tombol ditekan |
| EV-06 | reward_redeem_failed | Custom | Penukaran ditolak atau gagal | reward_id, error_type | ST-03-03, ST-03-04, ST-03-05 | Tingkat gagal penukaran | P1 | |

## 4. Parameter Dictionary

| Parameter | Tipe | Nilai yang diizinkan / contoh | Deskripsi | Dipakai di event | Scope | Register | Catatan |
|---|---|---|---|---|---|---|---|
| item_list_id | string | enum: reward_catalog | ID daftar | EV-02, EV-03 | Event | Tidak | Standar GA4 |
| item_list_name | string | Katalog Reward | Nama daftar | EV-02 | Event | Tidak | Standar GA4 |
| items | array | item_id: v25*, item_name: Voucher Belanja Rp25.000 | Reward yang tampil / dipilih | EV-02, EV-03 | Item | Tidak | Skema items GA4 |
| points_sufficient | boolean | true / false | Saldo cukup untuk reward yang dipilih | EV-03 | Event | Ya (dimension) | |
| reward_id | string | contoh: v25* | ID reward dari CMS Promo | EV-04, EV-06 | Event | Ya (dimension) | |
| points_required | number | contoh: 10000* | Harga poin reward | EV-04 | Event | Ya (metric) | Nilai dummy dari prototype |
| virtual_currency_name | string | enum: poin | Nama mata uang virtual | EV-05 | Event | Tidak | Standar GA4 |
| value | number | contoh: 10000* | Jumlah poin yang dipakai | EV-05 | Event | Tidak | Standar GA4 |
| item_name | string | contoh: v25* | Reward yang ditukar | EV-05 | Event | Tidak | Standar GA4 |
| error_type | string | enum: out_of_stock, daily_limit, network | Penyebab gagal | EV-06 | Event | Ya (dimension) | `network` = gangguan jaringan/sistem |

## 5. User Properties

| User property | Tipe | Nilai yang diizinkan / contoh | Deskripsi | Di-set saat | Register | Catatan |
|---|---|---|---|---|---|---|
| Tidak ada. | | | | | | |

## 6. Screen Tracking

| SCR-ID | Layar | page_path / screen_name | page_title | Metode | Catatan |
|---|---|---|---|---|---|
| SCR-01 | Home | /home · home | Home | History change / Auto (App) | |
| SCR-02 | Katalog Reward | /reward · reward_catalog | Katalog Reward | History change / Auto (App) | |
| SCR-03 | Detail Reward | /reward/detail · reward_detail | Detail Reward | History change / Auto (App) | Bottom sheet konfirmasi tidak di-track sebagai halaman (DF-01) |
| SCR-05 | Voucher Berhasil | /reward/success · reward_success | Voucher Berhasil | History change / Auto (App) | |
| SCR-06 | Voucher Saya | /voucher · my_vouchers | Voucher Saya | History change / Auto (App) | |

## 7. Not Tracked

| Sumber (ELM/ST) | Elemen / state | Alasan |
|---|---|---|
| ELM-01-01 | Tombol "Tukar Poin" di Home | Sudah tercakup EV-02 |
| ELM-01-02 | Link "Voucher Saya →" | Sudah tercakup EV-01 (SCR-06) |
| ELM-02-01 | Tombol kembali Katalog | Navigasi biasa |
| ELM-03-01 | Tombol kembali Detail | Navigasi biasa |
| ELM-03-03 | Tombol "Batal" | Tidak terkait metrik; pembatalan terlihat dari EV-04 tanpa EV-05/EV-06 |
| ELM-03-05 | Tombol "Coba Lagi" | Sudah tercakup EV-05 / EV-06 |
| ELM-03-06 | "Pilih reward lain" / "Tutup" | Navigasi biasa |
| ELM-05-01 | "Lihat Voucher Saya" | Sudah tercakup EV-01 (SCR-06) |
| ELM-05-02 | "Kembali ke Home" | Navigasi biasa |
| ELM-06-01 | "Lihat Katalog" | Sudah tercakup EV-02 |
| ST-02-01 | Badge "Habis" | Tidak terkait metrik |
| ST-03-02 | Loading | Loading state |
| — | Tombol Mode Spec, sidebar, Reset | Kontrol demo |

## 8. Spec dataLayer

*Untuk Web. App mengirim event dengan nama dan parameter yang sama lewat Firebase SDK.*

### EV-02 · view_item_list
**Kapan push:** setelah data katalog termuat.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ ecommerce: null });
window.dataLayer.push({
  event: "view_item_list",
  ecommerce: {
    item_list_id: "reward_catalog",
    item_list_name: "Katalog Reward",
    items: [{ item_id: "v25", item_name: "Voucher Belanja Rp25.000" }]
  }
});
```

### EV-03 · select_item
**Kapan push:** saat member memilih reward.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ ecommerce: null });
window.dataLayer.push({
  event: "select_item",
  points_sufficient: true,           // boolean
  ecommerce: {
    item_list_id: "reward_catalog",
    items: [{ item_id: "v25", item_name: "Voucher Belanja Rp25.000" }]
  }
});
```

### EV-04 · reward_redeem_started
**Kapan push:** saat bottom sheet konfirmasi terbuka.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "reward_redeem_started",
  reward_id: "v25",        // contoh*
  points_required: 10000   // number, contoh*
});
```

### EV-05 · spend_virtual_currency
**Kapan push:** setelah respons sukses (voucher terbit), bukan saat "Tukar Sekarang" ditekan.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "spend_virtual_currency",
  virtual_currency_name: "poin",
  value: 10000,            // number, contoh*
  item_name: "v25"
});
```

### EV-06 · reward_redeem_failed
**Kapan push:** setelah respons gagal diterima.

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "reward_redeem_failed",
  reward_id: "v25",
  error_type: "network"    // enum: out_of_stock | daily_limit | network
});
```

## 9. Konfigurasi GTM

*Hanya Web. Tidak berlaku untuk App — implementasi lewat Firebase SDK oleh tim mobile.*

### 9.1 Variables

| Nama variable | Tipe | Data Layer Variable Name / Nilai | Dipakai di tag |
|---|---|---|---|
| Const - GA4 ID | Constant | [TBD: G-XXXXXXX] | GA4 - Google tag |
| DLV - points_sufficient | Data Layer Variable (Version 2) | points_sufficient | GA4 - select_item |
| DLV - reward_id | Data Layer Variable (Version 2) | reward_id | GA4 - reward_redeem_started, GA4 - reward_redeem_failed |
| DLV - points_required | Data Layer Variable (Version 2) | points_required | GA4 - reward_redeem_started |
| DLV - virtual_currency_name | Data Layer Variable (Version 2) | virtual_currency_name | GA4 - spend_virtual_currency |
| DLV - value | Data Layer Variable (Version 2) | value | GA4 - spend_virtual_currency |
| DLV - item_name | Data Layer Variable (Version 2) | item_name | GA4 - spend_virtual_currency |
| DLV - error_type | Data Layer Variable (Version 2) | error_type | GA4 - reward_redeem_failed |

### 9.2 Triggers

| Nama trigger | Tipe | Event name | Kondisi |
|---|---|---|---|
| CE - view_item_list | Custom Event | view_item_list | All Custom Events |
| CE - select_item | Custom Event | select_item | All Custom Events |
| CE - reward_redeem_started | Custom Event | reward_redeem_started | All Custom Events |
| CE - spend_virtual_currency | Custom Event | spend_virtual_currency | All Custom Events |
| CE - reward_redeem_failed | Custom Event | reward_redeem_failed | All Custom Events |

### 9.3 Tags

| Nama tag | Tipe | Event name | Parameter (nama → variable) | Trigger |
|---|---|---|---|---|
| GA4 - Google tag | Google tag | — | Measurement ID → {{Const - GA4 ID}} | Initialization - All Pages |
| GA4 - view_item_list | GA4 Event | view_item_list | Send Ecommerce data (Data Layer) | CE - view_item_list |
| GA4 - select_item | GA4 Event | select_item | Send Ecommerce data; points_sufficient → {{DLV - points_sufficient}} | CE - select_item |
| GA4 - reward_redeem_started | GA4 Event | reward_redeem_started | reward_id → {{DLV - reward_id}}; points_required → {{DLV - points_required}} | CE - reward_redeem_started |
| GA4 - spend_virtual_currency | GA4 Event | spend_virtual_currency | virtual_currency_name → {{DLV - virtual_currency_name}}; value → {{DLV - value}}; item_name → {{DLV - item_name}} | CE - spend_virtual_currency |
| GA4 - reward_redeem_failed | GA4 Event | reward_redeem_failed | reward_id → {{DLV - reward_id}}; error_type → {{DLV - error_type}} | CE - reward_redeem_failed |

## 10. QA Checklist

| # | Cek | Cara | Status |
|---|---|---|---|
| 1 | Event P1 (EV-01, EV-02, EV-05, EV-06) muncul dengan parameter benar | GTM Preview | ☐ |
| 2 | Event dan parameter diterima; value & points_required bertipe number | GA4 DebugView | ☐ |
| 3 | spend_virtual_currency hanya terkirim sekali per penukaran (termasuk setelah "Coba Lagi") | GTM Preview | ☐ |
| 4 | Page view tidak dobel di SPA | GA4 DebugView | ☐ |
| 5 | Tidak ada PII di parameter | GTM Preview | ☐ |
| 6 | reward_redeem_failed terkirim dengan error_type yang benar untuk 3 kondisi gagal | GTM Preview | ☐ |
| 7 | 4 custom dimension/metric sudah didaftarkan | GA4 Admin | ☐ |
| 8 | Event App memakai nama & parameter yang sama | Firebase DebugView | ☐ |

## 11. Open Questions

| # | Pertanyaan | Terkait | PIC |
|---|---|---|---|
| 1 | Apakah gagal karena stok/batas harian ikut dihitung di guardrail tingkat gagal? | EV-06, metrik guardrail | PM |
| 2 | Measurement ID dan Container ID untuk m-site | §9 | Analyst |

## 12. Version History

| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| v0.1 | 13 Desember 2026 | Draft awal dari HANDBACK 11 Desember 2026 dan PRD v0.2 | PM |
