# dataLayer Spec & Konfigurasi GTM

Bagian ini menghasilkan section 8 (Spec dataLayer) dan section 9 (Konfigurasi GTM) di tracking plan.

## 1. Pola dataLayer

- Satu `dataLayer.push` per kejadian, dengan key `event` = **nama event GA4 final** (sama persis dengan Event Catalog), agar trigger GTM sederhana.
- Parameter ditulis **flat** di level atas object, dengan nama yang sama persis dengan nama parameter GA4.
- Untuk ecommerce, gunakan object `ecommerce` dengan `items[]` sesuai skema GA4, dan **kosongkan object ecommerce sebelum push baru**:

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({ ecommerce: null });
window.dataLayer.push({
  event: "purchase",
  ecommerce: {
    transaction_id: "T_12345",
    currency: "IDR",
    value: 150000,
    items: [{ item_id: "SKU_1", item_name: "Contoh produk", price: 150000, quantity: 1 }]
  }
});
```

- Event non-ecommerce:

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "reward_redeemed",
  reward_type: "voucher",
  points_spent: 500,
  screen_name: "reward_detail"
});
```

- Tipe data: angka dikirim sebagai **number** (bukan string), boolean sebagai `true`/`false`, enum sebagai string `snake_case`.
- Contoh nilai di spec adalah **contoh**, bukan nilai produksi. Nilai dummy dari HANDBACK ditandai `*`.
- Tulis **kapan** push dilakukan (misalnya "setelah API mengembalikan sukses", bukan "saat tombol diklik") bila event bermakna hasil.

## 2. Format section 8 di tracking plan

Untuk setiap event (kecuali `Auto`), tulis:

````markdown
### EV-03 · reward_redeemed
**Kapan push:** setelah respons sukses penukaran diterima (bukan saat tombol diklik).
**Sumber:** ELM-04-02, ST-04-01 · **Prioritas:** P1

```js
window.dataLayer = window.dataLayer || [];
window.dataLayer.push({
  event: "reward_redeemed",
  reward_type: "voucher",   // enum: voucher | merchandise
  points_spent: 500         // number
});
```
````

## 3. Konfigurasi GTM (section 9)

Tulis sebagai tiga tabel. Gunakan prefix nama yang konsisten agar mudah dicari di GTM.

**Variables** — satu Data Layer Variable (DLV) per parameter custom:

| Nama variable | Tipe | Data Layer Variable Name | Dipakai di tag |
|---|---|---|---|
| `DLV - reward_type` | Data Layer Variable (Version 2) | `reward_type` | `GA4 - reward_redeemed` |

**Triggers** — satu Custom Event trigger per event:

| Nama trigger | Tipe | Event name | Kondisi |
|---|---|---|---|
| `CE - reward_redeemed` | Custom Event | `reward_redeemed` | All Custom Events |

**Tags:**

| Nama tag | Tipe | Event name | Parameter (nama → variable) | Trigger |
|---|---|---|---|---|
| `GA4 - Google tag` | Google tag | — | Measurement ID → `{{Const - GA4 ID}}` | Initialization - All Pages |
| `GA4 - reward_redeemed` | GA4 Event | `reward_redeemed` | `reward_type` → `{{DLV - reward_type}}`; `points_spent` → `{{DLV - points_spent}}` | `CE - reward_redeemed` |

Catatan:
- Untuk ecommerce events, di tag GA4 Event centang **"Send Ecommerce data"** dengan sumber Data Layer; `items` tidak perlu dipetakan manual.
- Measurement ID ditulis sebagai variable konstanta (`Const - GA4 ID`) dengan nilai `[TBD: G-XXXXXXX]` kecuali user memberikannya.
- Bila memakai Consent Mode, tulis di catatan bahwa tag mengikuti setting consent yang ada; jangan mendesain banner consent di sini.
- Jika platform hanya App: tulis *"Tidak berlaku untuk App — implementasi lewat Firebase SDK oleh tim mobile"* dan tetap isi Event Catalog + Parameter Dictionary.

## 4. QA (section 10)

Checklist minimum:
1. GTM **Preview mode**: setiap event P1 muncul di timeline dengan parameter yang benar.
2. GA4 **DebugView**: event dan parameter diterima, tipe data benar (number bukan string).
3. Tidak ada event yang terkirim dua kali (cek page view di SPA).
4. Tidak ada PII di parameter mana pun.
5. Skenario gagal/error memicu event `*_failed` dengan `error_type` yang benar.
6. Custom dimension yang ditandai *Register = Ya* sudah dibuat di GA4 Admin.
7. Kontrol demo/staging tidak mengirim ke property produksi.
