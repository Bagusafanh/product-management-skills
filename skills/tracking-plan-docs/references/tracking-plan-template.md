# TRACKING-PLAN Template (ikuti persis)

Nama file: `product-docs/<PROJECT-ID>-TRACKING-PLAN_v<versi>.md`, contoh `product-docs/APP-2026-XXX-TRACKING-PLAN_v0.1.md`. Project ID **sama** dengan URS/PRD/HANDBACK.

Aturan format (dibaca oleh `build_xlsx.py`):
- Setiap section diawali `## <nomor>. <Judul>` persis seperti di bawah; setiap tabel menjadi satu sheet.
- **Jangan mengganti nama kolom** di tabel Event Catalog (§3), Parameter Dictionary (§4), dan User Properties (§5), karena dipakai untuk validasi.
- Kolom `Parameter` di Event Catalog berisi nama parameter dipisah koma.
- Jangan menghapus section. Kalau kosong, tulis "Tidak ada."

````markdown
# Tracking Plan — <Project Name>

| Field | Value |
|---|---|
| Document ID | <PROJECT-ID>-TRACKING-PLAN |
| Project ID | <PROJECT-ID> |
| Version | v0.1 |
| Status | Draft |
| Date | <DD Bulan YYYY> |
| Source HANDBACK | <PROJECT-ID>-PROTOTYPE-HANDBACK (tanggal) |
| Source PRD | <PRD ID> <versi> / Tidak ada |
| Prototype Link | <URL dari HANDBACK / [TBD]> |
| Platform | <Web / App / Web + App> |
| GA4 Measurement ID | <G-XXXX / [TBD]> |
| GTM Container ID | <GTM-XXXX / [TBD]> |
| Owner | <PM> |
| Prepared via | skill tracking-plan-docs |

## 1. Ringkasan

| Item | Jumlah |
|---|---|
| Event total | <n> (Recommended <a> · Custom <b> · Auto <c>) |
| Prioritas | P1 <x> · P2 <y> · P3 <z> |
| Parameter | <n> (custom dimension perlu didaftarkan: <m>) |
| Metric Coverage | <Covered x> · <Partial y> · <Gap z> · <Di luar GA4 w> dari <total> metrik |
| ELM/ST tidak di-track | <n> |
| Open questions | <n> |

**Perlu perhatian:** <maks 3 poin>

## 2. Metric Coverage

| Metrik | Jenis | Rumus | Event | Dimensi | Sumber data | Status | Catatan |
|---|---|---|---|---|---|---|---|
| <dari PRD §4> | <Lagging/Leading/Guardrail> | <...> | <EV-xx, EV-yy> | <parameter> | <GA4 / Di luar GA4 / Gabungan> | <Covered/Partial/Gap/Di luar GA4> | <...> |

## 3. Event Catalog

| Event ID | Event | Jenis | Trigger (kapan dikirim) | Parameter | Sumber | Metrik | Prioritas | Catatan |
|---|---|---|---|---|---|---|---|---|
| EV-01 | page_view | Auto | Setiap pindah halaman | page_location, page_title | SCR-01..SCR-06 | <...> | P1 | Enhanced measurement |
| EV-02 | <event_name> | <Recommended/Custom/Auto> | <...> | <param_a, param_b> | <ELM-xx / ST-xx> | <metrik> | <P1/P2/P3> | <...> |

## 4. Parameter Dictionary

| Parameter | Tipe | Nilai yang diizinkan / contoh | Deskripsi | Dipakai di event | Scope | Register | Catatan |
|---|---|---|---|---|---|---|---|
| <param_name> | <string/number/boolean> | <enum: a, b / contoh: 500> | <...> | <EV-xx> | <Event/Item> | <Ya (dimension/metric) / Tidak> | <...> |

## 5. User Properties

| User property | Tipe | Nilai yang diizinkan / contoh | Deskripsi | Di-set saat | Register | Catatan |
|---|---|---|---|---|---|---|
| <name> | <...> | <...> | <...> | <...> | <Ya / Tidak> | <...> |

## 6. Screen Tracking

| SCR-ID | Layar | page_path / screen_name | page_title | Metode | Catatan |
|---|---|---|---|---|---|
| SCR-01 | <...> | <...> | <...> | <Auto / History change / Virtual page view / Tidak di-track> | <...> |

## 7. Not Tracked

| Sumber (ELM/ST) | Elemen / state | Alasan |
|---|---|---|
| <ELM-xx> | <...> | <Navigasi biasa / Sudah tercakup EV-xx / Kontrol demo / Tidak terkait metrik / Berisiko PII> |

## 8. Spec dataLayer

<Satu sub-section per event non-Auto sesuai datalayer-gtm-guide.md §2.>

## 9. Konfigurasi GTM

### 9.1 Variables

| Nama variable | Tipe | Data Layer Variable Name / Nilai | Dipakai di tag |
|---|---|---|---|
| Const - GA4 ID | Constant | <G-XXXX / [TBD]> | GA4 - Google tag |

### 9.2 Triggers

| Nama trigger | Tipe | Event name | Kondisi |
|---|---|---|---|
| CE - <event> | Custom Event | <event> | All Custom Events |

### 9.3 Tags

| Nama tag | Tipe | Event name | Parameter (nama → variable) | Trigger |
|---|---|---|---|---|
| GA4 - Google tag | Google tag | — | Measurement ID → {{Const - GA4 ID}} | Initialization - All Pages |

## 10. QA Checklist

| # | Cek | Cara | Status |
|---|---|---|---|
| 1 | Event P1 muncul dengan parameter benar | GTM Preview | ☐ |

## 11. Open Questions

| # | Pertanyaan | Terkait | PIC |
|---|---|---|---|
| 1 | <termasuk semua [cek PM]> | <EV/ELM/metrik> | <PM / Dev / Analyst> |

## 12. Version History

| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| v0.1 | <DD Bulan YYYY> | Draft awal dari HANDBACK <tanggal> | <PM> |
````
