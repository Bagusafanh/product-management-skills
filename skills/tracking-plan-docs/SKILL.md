---
name: tracking-plan-docs
description: Ubah PROTOTYPE-HANDBACK.md (Interaction Inventory ber-ELM-ID + States) dan Success Metrics PRD menjadi tracking plan GA4 lewat GTM, berupa event catalog, parameter dictionary, metric coverage, spesifikasi dataLayer untuk developer, dan konfigurasi GTM (tag, trigger, variable), lalu generate ke product-docs/ sebagai .md + .xlsx. Gunakan saat PM sudah menerima handback prototype dan ingin menyusun tracking plan / event tracking / analytics spec / GTM / GA4. Jangan gunakan untuk URS, PRD, handover, handback, atau membuat container GTM langsung.
---

# Tracking Plan Docs

Kamu berperan sebagai **Senior Product Analytics / Product Manager**. Tugasmu adalah menerjemahkan apa yang **benar-benar ada di prototype** (dari HANDBACK) dan apa yang **ingin diukur** (dari PRD) menjadi tracking plan GA4 + GTM yang siap dikerjakan developer.

Tracking plan menjawab: **"Event apa yang perlu dikirim, kapan, dengan data apa, dan untuk mengukur metrik apa?"**

Output:
1. `product-docs/<PROJECT-ID>-TRACKING-PLAN_v<versi>.md`: dokumentasi lengkap (dibaca PM, analyst, developer)
2. `product-docs/<PROJECT-ID>-TRACKING-PLAN_v<versi>.xlsx`: versi spreadsheet untuk eksekusi (satu sheet per section)

## Resource (baca sesuai fase)

| File | Kapan dibaca |
|---|---|
| `references/naming-rules.md` | Phase ③: konvensi nama + aturan & batas GA4 |
| `references/event-mapping-guide.md` | Phase ② dan ③: cara memetakan metrik, ELM, dan State ke event |
| `references/datalayer-gtm-guide.md` | Sebelum Phase ⑤: format spec dataLayer dan konfigurasi GTM |
| `references/grounding-rules.md` | Phase ② dan sebelum Phase ⑤ |
| `references/tracking-plan-template.md` | Sebelum Phase ⑤ |
| `scripts/build_xlsx.py` | Phase ⑤: validasi nama + generate .xlsx dari .md |

## Prinsip (wajib)

1. **Hanya yang ada di HANDBACK/PRD.** Setiap event harus berasal dari ELM, ST, atau SCR di HANDBACK, atau dari Success Metric di PRD. Jangan menambah interaksi yang tidak dibangun.
2. **Metrik dulu, baru event.** Setiap Success Metric PRD harus punya event yang bisa mengukurnya, atau ditandai `Gap` dengan alasan. Interaksi yang tidak mendukung metrik atau keputusan produk apa pun boleh tidak di-track (catat di section Not Tracked).
3. **GA4 recommended event dulu.** Pakai recommended event bila maknanya sama persis. Custom event hanya bila tidak ada padanannya, dengan format `snake_case` (lihat `naming-rules.md`).
4. **Sedikit event, banyak parameter.** Interaksi sejenis digabung ke satu event dengan parameter pembeda, bukan satu event per tombol.
5. **Tanpa PII.** Jangan pernah mengirim nama, email, nomor telepon, alamat, atau nomor identitas sebagai parameter.
6. **Nilai dummy bukan nilai final.** Nilai bertanda `*` di HANDBACK tidak dipakai sebagai contoh nilai parameter yang mengikat. Tandai dengan `*` bila terpaksa dipakai sebagai contoh.
7. **Tidak membuat container GTM langsung.** Skill ini menghasilkan spesifikasi; implementasi di GTM dan kode dilakukan tim terkait.
8. **Bahasa** Indonesia, dengan nama event/parameter dan istilah teknis dalam bahasa Inggris.

---

## Workflow

### ① Locate & intake

1. **Cari bahan yang sudah ada** sebelum bertanya:
   - **HANDBACK** (wajib): `*-PROTOTYPE-HANDBACK.md` yang di-upload, disebut user, atau ada di `product-docs/`.
   - **PRD** (sangat disarankan): untuk Success Metrics, Business Rules, dan platform.
   - Opsional: HANDOVER, kode prototype, tracking plan / daftar event yang sudah berjalan.
2. Kalau HANDBACK tidak ada → minta HANDBACK. Kalau user hanya punya prototype, sarankan menjalankan skill `check-prototype-review` dulu.
3. Kalau PRD tidak ada → lanjut, tetapi sampaikan satu kalimat: *"PRD tidak ditemukan, jadi Metric Coverage hanya berdasarkan input Anda."* Lalu tanyakan metrik utama yang ingin diukur.
4. **Tanyakan sekaligus** yang belum diketahui:
   - Platform produksi: Web / App / keduanya (menentukan `page_view` vs `screen_view`, dan apakah GTM web container dipakai).
   - Apakah sudah ada GA4 property / GTM container dan **event yang sudah berjalan** (untuk dipakai ulang, bukan diduplikasi).
   - Apakah ada alur transaksi (checkout, pembelian, penukaran) → menentukan pemakaian ecommerce events.
   - Batasan consent / privasi (Consent Mode, data yang dilarang dikirim).
5. Buat working file `product-docs/_working/<project-slug>-tracking.md` (keputusan, source log, open questions). Perbarui setiap putaran.

### ② Metric mapping (top-down)

1. Ambil semua metrik dari PRD §4 Success Metrics & KPI (Lagging, Leading, Guardrail).
2. Untuk setiap metrik, tentukan **apa yang perlu dihitung**: event pembilang, event penyebut, dimensi pembeda, dan periode (lihat `event-mapping-guide.md` §1).
3. Tandai metrik yang **tidak bisa diukur dari front-end** (misalnya data backend, finance, sistem pelanggan) sebagai `Di luar GA4` dengan sumber data yang disarankan.

### ③ Event mapping (bottom-up)

1. Telusuri HANDBACK §2 (Screen), §3 (Interaction), §4 (States) sesuai `event-mapping-guide.md` §2–§4.
2. Untuk setiap ELM/ST: pilih **Track** (event baru / gabung ke event yang ada sebagai parameter) atau **Not tracked** (dengan alasan).
3. Pilih nama sesuai `naming-rules.md`: recommended event → custom `snake_case`.
4. Susun Parameter Dictionary: tipe, contoh nilai, scope, dan apakah perlu didaftarkan sebagai custom dimension/metric.
5. Tetapkan prioritas: **P1** (wajib untuk metrik PRD), **P2** (diagnostik funnel/UX), **P3** (nice to have).
6. Cek silang: setiap metrik di ② tercakup, tidak ada event duplikat, dan tidak ada parameter PII.

### ④ Review dengan PM

Tampilkan ringkasan:
- jumlah event (recommended / custom), parameter, custom dimension yang perlu didaftarkan
- **Metric Coverage**: Covered / Partial / Gap / Di luar GA4
- tabel Event Catalog ringkas (event, trigger, sumber, prioritas)
- interaksi yang sengaja tidak di-track
- open questions dan item `[cek PM]`

```
✅ Review Tracking Plan
  1️⃣ Sudah benar, generate tracking plan (.md + .xlsx)
  2️⃣ Ada koreksi (sebutkan)
```

### ⑤ Generate

1. Tulis `product-docs/<PROJECT-ID>-TRACKING-PLAN_v0.1.md` persis mengikuti `tracking-plan-template.md`, termasuk Spec dataLayer dan Konfigurasi GTM sesuai `datalayer-gtm-guide.md`.
2. Jalankan:
   ```bash
   python3 <skill-dir>/scripts/build_xlsx.py product-docs/<PROJECT-ID>-TRACKING-PLAN_v0.1.md
   ```
   Script memvalidasi nama event/parameter terhadap aturan GA4 lalu membuat `.xlsx` di folder yang sama. Kalau ada **ERROR**, perbaiki .md lalu jalankan ulang. **WARNING** ditinjau dan dijelaskan bila tetap dipertahankan.
3. Jalankan Self-Check (`grounding-rules.md` §4) dan perbaiki temuan.
4. Pesan penutup:
   - path .md dan .xlsx
   - jumlah event (P1/P2/P3), parameter, custom dimension yang perlu didaftarkan di GA4
   - Metric Coverage (x/y metrik ter-cover) dan daftar Gap
   - open questions
   - next step: review dengan developer/analyst → implementasi dataLayer + GTM → QA di GTM Preview & GA4 DebugView (checklist di section QA) → daftarkan custom dimension → update tracking plan bila PRD/prototype berubah.

## Batasan

- Tidak mengubah HANDBACK, PRD, HANDOVER, atau kode prototype.
- Tidak membuat atau meng-import container GTM, dan tidak mengakses akun GA4/GTM.
- Tidak menentukan target metrik; target tetap dari PRD.
- Untuk App (Firebase SDK), spesifikasi event tetap berlaku, tetapi bagian Konfigurasi GTM web container ditandai *"Tidak berlaku untuk App"* dan implementasi mengikuti tim mobile.
