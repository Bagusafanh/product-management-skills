# Event Mapping Guide

## 1. Metrik → kebutuhan data (top-down)

Untuk setiap metrik di PRD §4, isi:

| Kolom | Pertanyaan |
|---|---|
| Rumus | Bagaimana metrik dihitung? (misalnya `users redeem_success / users reward_page_viewed`) |
| Event pembilang / penyebut | Event apa yang menghasilkan angka atas dan bawah? |
| Dimensi | Parameter apa yang dibutuhkan untuk memecah metrik (channel, tipe reward, step)? |
| Sumber | `GA4` / `Di luar GA4` (backend, finance, sistem pelanggan, database) / `Gabungan` |
| Status | `Covered` / `Partial` (butuh asumsi atau data tambahan) / `Gap` (belum bisa diukur) / `Di luar GA4` |

Contoh:

| Metrik | Rumus | Event | Status |
|---|---|---|---|
| Redemption rate | user `spend_virtual_currency` ÷ user `view_promotion` (halaman reward) | EV-03, EV-05 | Covered |
| Retensi minggu ke-2 | cohort retention GA4 dari user aktif | (auto) + EV-01 | Covered |
| Biaya reward per user | total nilai voucher ÷ user aktif | — | Di luar GA4 (data finance) |

Metrik **Guardrail** (misalnya tingkat error, waktu muat) juga wajib dipetakan, biasanya ke event gagal/error.

## 2. Screen → page/screen tracking

- **Web multi-page:** `page_view` otomatis. Catat `page_path` / `page_title` per SCR di section Screen Tracking.
- **Web SPA (tanpa reload saat pindah layar):** aktifkan *page changes based on browser history events* di enhanced measurement, **atau** kirim virtual page view lewat dataLayer (`virtual_page_view` → tag GA4 `page_view` dengan `page_location`/`page_title`). Pilih satu, jangan dua-duanya agar tidak dobel.
- **Layar yang bukan halaman** (modal, bottom sheet, tab, step dalam wizard): jangan jadikan page view. Gunakan event tampilan spesifik (misalnya `reward_detail_viewed`) hanya bila dibutuhkan metrik/funnel.
- **App:** `screen_view` otomatis lewat SDK; catat `screen_name` per SCR.
- Layar CMS/admin internal biasanya **tidak** di-track di property produk, kecuali PRD meminta.

## 3. Interaction (ELM) → event

Telusuri HANDBACK §3 baris per baris:

| Jenis ELM | Panduan |
|---|---|
| Tombol aksi utama (CTA yang menggerakkan funnel/metrik) | **Track** (P1). Event bermakna hasil (`reward_redeemed`) lebih baik daripada event klik (`cta_clicked`) bila hasilnya bisa dipastikan |
| Tombol navigasi biasa (back, close, menu) | Biasanya **Not tracked**; page/screen view sudah cukup |
| Link ke konten / kartu | `select_content` dengan `content_type` + `content_id` |
| Input form | Jangan track per ketikan. Track `form_start`/`form_submit` via enhanced measurement atau event hasil (`sign_up`, `generate_lead`). **Jangan kirim isi input** |
| Toggle / filter / sort / tab | Satu event (`filter_applied`, `tab_selected`) dengan parameter nilai |
| Gesture (swipe, pull to refresh) | Track hanya bila menjadi pembeda perilaku yang dibutuhkan metrik |
| Kontrol demo (Mode Spec, Panduan Demo, Reset) | **Tidak pernah di-track** (bukan fitur produksi) |

**Klik vs hasil:** untuk aksi yang bisa gagal, kirim event **setelah hasil diketahui** (sukses → `*_completed`/recommended event; gagal → `*_failed` + `error_type`). Kirim event klik terpisah hanya bila perlu mengukur niat (intent) vs keberhasilan.

**Penggabungan:** kalau ≥ 2 ELM punya makna sama di layar berbeda (misalnya tombol "Tukar" di home dan di detail), gabungkan ke satu event dengan parameter `screen_name` / `cta_id`.

## 4. States (ST) → event

| State | Panduan |
|---|---|
| Sukses | Biasanya sudah tercakup event hasil di §3; jangan dobel |
| Gagal / error | **Track** (`<object>_failed` + `error_type`), penting untuk Guardrail |
| Kosong (empty state) | Track bila mempengaruhi metrik (misalnya "belum ada reward" → peluang onboarding) |
| Batas (limit tercapai, kuota habis) | Track bila terkait Business Rule yang perlu dimonitor |
| Loading / Disabled | Umumnya **Not tracked** |

## 5. Prioritas

| Prioritas | Arti |
|---|---|
| **P1** | Wajib untuk menghitung metrik PRD (Lagging/Leading/Guardrail). Release tidak boleh tanpa ini |
| **P2** | Diagnostik funnel/UX: membantu menjelaskan kenapa metrik naik/turun |
| **P3** | Nice to have; boleh ditunda |

## 6. Not Tracked

Setiap ELM/ST yang tidak di-track dicatat dengan alasan singkat: `Navigasi biasa`, `Sudah tercakup EV-xx`, `Kontrol demo`, `Tidak terkait metrik`, `Loading state`, `Berisiko PII`. Ini membuktikan semua elemen sudah ditinjau.

## 7. Custom dimension

Parameter custom **tidak muncul di laporan standar GA4** sebelum didaftarkan sebagai custom dimension/metric. Tandai `Ya` di kolom *Register* hanya untuk parameter yang dipakai untuk memecah metrik atau laporan. Ingat kuota: 50 event-scoped dimension untuk property standar.
