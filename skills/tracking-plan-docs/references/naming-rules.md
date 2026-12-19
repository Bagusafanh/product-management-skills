# Naming Rules — event & parameter GA4

## 1. Urutan memilih nama event

1. **Automatically collected / enhanced measurement** sudah menangkapnya? (misalnya `page_view`, `scroll`, `file_download`, `form_start`, `form_submit`, `view_search_results`). Kalau ya → **jangan buat event baru**; cukup catat di Event Catalog sebagai `Auto` dan pastikan setting enhanced measurement-nya.
2. **Recommended event** GA4 yang maknanya **sama persis**? → pakai nama dan parameter standarnya.
3. Selain itu → **custom event** dengan konvensi di §3.

> Daftar recommended event dan nama yang dicadangkan bisa berubah. Kalau ragu, cek dokumentasi resmi GA4 ("Recommended events" dan "Event naming rules") sebelum finalisasi.

## 2. Recommended events yang sering dipakai

| Kebutuhan | Event | Parameter kunci |
|---|---|---|
| Daftar akun | `sign_up` | `method` |
| Login | `login` | `method` |
| Pencarian | `search` | `search_term` |
| Memilih konten (kartu, banner, artikel, tab konten) | `select_content` | `content_type`, `content_id` |
| Berbagi | `share` | `method`, `content_type`, `item_id` |
| Mulai / selesai onboarding atau tutorial | `tutorial_begin`, `tutorial_complete` | — |
| Kirim lead / form minat | `generate_lead` | `currency`, `value` |
| Dapat / pakai poin atau saldo virtual | `earn_virtual_currency`, `spend_virtual_currency` | `virtual_currency_name`, `value`, `item_name` |
| Lihat daftar produk / produk | `view_item_list`, `view_item` | `items[]` |
| Pilih produk dari daftar | `select_item` | `item_list_id`, `items[]` |
| Keranjang | `add_to_cart`, `remove_from_cart`, `view_cart` | `currency`, `value`, `items[]` |
| Checkout | `begin_checkout`, `add_shipping_info`, `add_payment_info` | `currency`, `value`, `items[]` |
| Transaksi selesai | `purchase` | `transaction_id`, `currency`, `value`, `items[]` |
| Promo | `view_promotion`, `select_promotion` | `promotion_id`, `promotion_name` |

Gunakan ecommerce events hanya bila memang ada alur transaksi, karena laporan ecommerce GA4 bergantung pada nama dan struktur `items[]` yang standar.

## 3. Konvensi custom event

- **Format:** `snake_case`, huruf kecil semua, bahasa Inggris.
- **Pola:** `<object>_<action>` dengan action berbentuk lampau atau kata kerja yang konsisten. Pilih satu gaya per project dan pakai konsisten. Default: `object_action` (contoh `reward_redeemed`, `filter_applied`, `cta_clicked`, `streak_viewed`).
- **Jangan** memasukkan nama layar, teks tombol, ID, atau nilai ke dalam nama event (`click_tukar_poin_home` ❌ → `cta_clicked` + `cta_id`, `screen_name` ✅).
- **Jangan** memakai teks UI sebagai nama event, karena copy bisa berubah.
- Panjang ideal ≤ 32 karakter agar ada ruang (batas keras 40).
- Error/gagal: gunakan nama spesifik (`<object>_failed`, misalnya `redeem_failed`) dengan parameter `error_type`. **Jangan** memakai nama `error` (dicadangkan).
- Hindari nama generik yang dicadangkan seperti `click`, `error`, `page_view`, `scroll`, `form_submit`.

## 4. Konvensi parameter

- `snake_case`, huruf kecil, bahasa Inggris.
- Pakai **nama parameter standar GA4** bila ada (`method`, `content_type`, `item_id`, `value`, `currency`, `search_term`).
- Parameter pembeda yang umum dipakai ulang:

| Parameter | Isi |
|---|---|
| `screen_name` | Nama layar stabil dalam `snake_case` (bukan judul UI) |
| `cta_id` | ID tombol stabil, misalnya diturunkan dari label fungsi (`redeem_now`) |
| `ui_element_id` | (opsional) ELM-ID dari HANDBACK, untuk ketertelusuran QA |
| `error_type` | Kategori error terkontrol (`insufficient_points`, `network`, `validation`) |
| `step_name` / `step_number` | Posisi dalam funnel multi-langkah |

- Nilai enum: huruf kecil `snake_case`, daftar nilai yang diizinkan ditulis di Parameter Dictionary.
- **Tanpa PII**: dilarang `email`, `phone`, `name`, `address`, nomor identitas, atau teks bebas yang bisa berisi data pribadi.

## 5. Aturan & batas GA4 (divalidasi oleh `build_xlsx.py`)

| Aturan | Nilai |
|---|---|
| Karakter nama event & parameter | Diawali huruf; hanya huruf, angka, underscore; tanpa spasi |
| Case sensitive | `my_event` ≠ `My_Event` |
| Panjang nama event | ≤ 40 karakter |
| Panjang nama parameter | ≤ 40 karakter |
| Panjang nilai parameter | ≤ 100 karakter (pengecualian: `page_title` 300, `page_referrer` 420, `page_location` 1.000) |
| Parameter per event | ≤ 25 |
| User property | ≤ 25 per property; nama ≤ 24 karakter; nilai ≤ 36 karakter |
| Custom dimension (property standar) | 50 event-scoped, 25 user-scoped; custom metric 50 |
| Prefix terlarang untuk parameter & user property | `_`, `firebase_`, `ga_`, `google_`, `gtag.` |
| Event web yang dicadangkan (contoh) | `ad_impression`, `app_remove`, `app_store_refund`, `app_store_subscription_cancel`, `app_store_subscription_renew`, `click`, `error`, `file_download`, `first_open`, `first_visit`, `form_start`, `form_submit`, `in_app_purchase`, `page_view`, `scroll`, `session_start`, `user_engagement`, `view_complete`, `video_progress`, `video_start`, `view_search_results` |
| Parameter yang dicadangkan (contoh) | `cid`, `customer_id`, `customerid`, `dclid`, `gclid`, `session_id`, `sessionid`, `sid`, `srsltid`, `uid`, `user_id`, `userid` |

Catatan: `page_view` dan enhanced measurement events **boleh muncul** di Event Catalog dengan Jenis `Auto` (dikirim otomatis oleh GA4), tetapi tidak boleh dibuat sebagai custom event baru dengan nama yang sama.

`user_id` GA4 dikirim lewat field konfigurasi User-ID (bukan event parameter biasa) dan hanya berisi ID internal yang tidak bisa mengidentifikasi orang secara langsung.
