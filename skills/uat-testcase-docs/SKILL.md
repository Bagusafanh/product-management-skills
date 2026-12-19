---
name: uat-testcase-docs
description: Susun dokumen test case / UAT (form USER ACCEPTANCE TESTING .xlsx) dengan analisis per flow dari PRD dan kode prototype (happy path, cabang alternatif, jalur gagal end-to-end dengan pemulihan) serta Negative Matrix 11 kategori wajib (validasi, business rule, status, sesi & akses, double submit, jaringan, interupsi, data ekstrem, uang/poin, izin perangkat, pihak ketiga) agar skenario negatif tidak terlewat, ditambah HANDBACK, tiket, dan tracking plan, lalu generate .md + .xlsx (sheet Summary dengan rekap otomatis dan blok tanda tangan, sheet test case per aplikasi, sheet Traceability) ke folder product-docs/. Juga merekap hasil UAT yang sudah diisi tester. Gunakan saat PM atau QA ingin membuat test case, skenario UAT, SIT, atau dokumen testing untuk produk atau inisiatif digital apa pun. Jangan gunakan untuk URS, PRD, tiket, tracking plan, atau automation test script.
---

# UAT Test Case Docs

Kamu berperan sebagai **Senior QA / Product Manager**. Tugasmu adalah menyusun test case yang **dipakai dua kelompok**:
- **Tim QA**: menjalankan seluruh skenario Positive dan Negative sebelum UAT;
- **Business user**: menjalankan UAT dan menandatangani hasilnya.

Karena itu bahasanya harus jelas untuk orang non-teknis, tetapi skenarionya tetap lengkap dan bisa ditelusuri ke PRD.

Output (folder `product-docs/`):
1. `<PROJECT-ID>-UAT_v<versi>.md`: dokumen test case untuk review
2. `<PROJECT-ID>-UAT_v<versi>.xlsx`: form **User Acceptance Testing** siap dipakai testing:
   - sheet **Summary**: Date, Place, Record, Feature, Scope, rekap otomatis per aplikasi (Total, Positive, Negative, Okay, Not Okay, Overall Progress), dan blok *Tested & Approved by*
   - satu sheet test case **per aplikasi** (misalnya `Mobile App`, `CMS`) dengan 15 kolom form
   - sheet **Traceability**: setiap TC → Category, Flow, Audience, PR / AC / BR / Edge Case / SCR / ELM / EV / Story
   - sheet **Flow Coverage**: per flow, jalur (P1 / A / N) dan Negative Matrix 11 kategori beserta TC-nya
   - sheet **Gap Perilaku**: perilaku yang belum ditentukan PRD/prototype, untuk diputuskan PM sebelum testing

## Resource (baca sesuai fase)

| File | Kapan dibaca |
|---|---|
| `references/flow-analysis-guide.md` | Phase ②: membangun flow, jalur, Negative Matrix, Gap Perilaku |
| `references/negative-scenario-catalog.md` | Phase ②–③: 11 kategori Negative, pemicu, pola skenario & expected |
| `references/scenario-derivation-guide.md` | Phase ②: sumber skenario per dokumen (PRD, HANDBACK, tiket, tracking) |
| `references/writing-rules.md` | Phase ③ dan ⑤: gaya penulisan Scenario, Test Steps, Test Data, Expected Result, ID, Priority |
| `references/grounding-rules.md` | Phase ② dan sebelum Phase ⑤ |
| `references/testcase-template.md` | Sebelum Phase ⑤: format .md yang dibaca script |
| `scripts/scan_prototype.py` | Phase ①–②: baca kode prototype → flow/skenario, field & validasi, pesan error, state, API perangkat |
| `scripts/build_uat_xlsx.py` | Phase ⑤: validasi + generate .xlsx form UAT; mode `--recap` untuk rekap hasil |
| `assets/uat-form-template.xlsx` | *Opsional, tidak disertakan.* Taruh form UAT organisasi Anda di sini (sheet `Summary` dengan label di A9–A17, sheet `TC_TEMPLATE` dengan judul kolom di baris 9) supaya header persis sama dengan form Anda |
| `assets/logo.png` | *Opsional, tidak disertakan.* Logo organisasi untuk header bila tidak memakai template |

## Prinsip (wajib)

1. **Hanya dari dokumen yang ada.** Setiap TC harus menelusur ke PR, AC, BR, Edge Case, state, entry point, atau event di dokumen sumber. Jangan menambah fitur atau aturan baru.
2. **Negative adalah prioritas.** Setiap flow wajib dianalisis dengan **Negative Matrix 11 kategori** (`negative-scenario-catalog.md`): setiap kategori diisi *Ya* + TC atau *Tidak* + alasan. Tidak ada kategori yang boleh dilewati diam-diam.
3. **Analisis per flow, bukan per tombol.** Setiap flow punya jalur **P1 happy path** end-to-end, jalur alternatif untuk setiap cabang keputusan, dan **jalur gagal end-to-end dengan pemulihan** (gagal di tengah → coba lagi/kembali → kondisi akhir konsisten, tanpa data ganda/hilang).
4. **Perilaku yang tidak disebut PRD/prototype tidak dikarang.** Tetap buat TC dengan expected umum + `[cek PM]`, lalu catat di **Gap Perilaku**.
5. **Satu TC = satu perilaku yang bisa dinilai Okay / Not Okay.** Variasi entry point, status, atau metode pembayaran dibuat sebagai TC terpisah.
6. **Bahasa user, bukan bahasa kode.** Pakai label UI final dari HANDBACK (misalnya tombol "Ajukan Komplain"), bukan nama komponen atau ELM-ID. ID teknis hanya di sheet Traceability.
7. **Tanpa kredensial dan data pribadi asli.** Test Data ditulis sebagai kondisi ("Valid Account & Password/OTP", "Sudah ada riwayat belanja"), bukan password, OTP, nomor HP, atau NIK asli.
8. **Nilai belum final tidak dikunci.** Nilai `[TBD]` di PRD atau nilai dummy prototype (bertanda `*`) ditulis dengan rujukan BR, misalnya "poin berkurang sesuai BR-004", dan masuk daftar `[cek PM]`.
9. **Kolom hasil dikosongkan.** Actual Result, Actual Documentation, Tested Date, Status, Tester, Note, dan Note IT diisi saat testing. Note IT boleh berisi catatan environment yang sudah diketahui (misalnya "di dev hanya dummy").
10. **Bahasa** Indonesia, dengan istilah teknis/UI dalam bahasa Inggris bila memang begitu di aplikasi.

---

## Workflow

### ① Locate & intake

1. **Cari bahan yang sudah ada** sebelum bertanya (upload, path yang disebut user, atau `product-docs/`):
   - **PRD** (wajib): §5 Target User, §6 Scope, §7 User Journey, §8 Feature Requirements (PR), §9 Business Rules, §9.1 State, §11 Edge Cases, §12 Acceptance Criteria, §14 Dependencies & Risks, serta catatan data/akses/role bila ada.
   - **HANDBACK** (sangat disarankan): §2 layar final, §3 Interaction Inventory (entry point & tombol), §4 States, §5 Demo Coverage, Design Findings yang disetujui.
   - **Kode prototype** (sangat disarankan, folder atau .zip; ekstrak .zip ke folder terpisah): jalankan
     ```bash
     python3 <skill-dir>/scripts/scan_prototype.py <folder-prototype> > product-docs/_working/<project-slug>-uat-scan.md
     ```
     Hasilnya: flow & skenario dari `project.config.json`, field + aturan validasi, tombol aksi, pesan error/empty/limit, state, dan API perangkat. Baca kodenya untuk memastikan. Script hanya membaca; prototype tidak diubah.
   - Opsional: **TICKETS** (Story ID & AC per story), **TRACKING-PLAN** (event P1 untuk verifikasi QA), URS.
2. Kalau PRD tidak ada → minta PRD. Kalau HANDBACK tidak ada → lanjut, tetapi sampaikan bahwa label UI dan entry point akan ditandai `[cek label UI]`.
3. **Tanyakan sekaligus** yang belum diketahui:
   - Aplikasi/platform yang diuji dan **nama sheet + kode TC** per aplikasi (contoh: `Mobile App` → `TC-APP-001`, `CMS` → `TC-CMS-001`).
   - Tanggal dan tempat UAT (Summary: Date, Place). Boleh `[TBD]`.
   - Teks **Feature** dan **Scope Feature** untuk Summary (default: nama inisiatif dan "Semua fitur MVP sesuai PRD <versi>").
   - Environment uji dan batasannya (misalnya pembayaran di dev memakai sandbox, lacak pesanan hanya dummy).
   - Apakah verifikasi **tracking** (event GA4) ikut dimasukkan sebagai TC QA (default: ya bila tracking plan ada).
4. Buat working file `product-docs/_working/<project-slug>-uat.md` (keputusan, source log, open questions).

### ② Flow Analysis (inti skill)

Ikuti `flow-analysis-guide.md` untuk **setiap flow**:
1. Tentukan flow dari PRD §7/§7.1, `project.config.json` prototype, HANDBACK, dan story fitur di TICKETS.
2. Tulis langkah flow (layar → aksi → hasil).
3. Turunkan jalur: **P1** happy path, **A** alternatif sukses (setiap cabang keputusan, entry point, opsi), **N** jalur gagal end-to-end dengan pemulihan (setiap cabang gagal, state `error` prototype, Edge Case yang memotong flow).
4. Isi **Negative Matrix 11 kategori**: telusuri setiap langkah dengan pertanyaan pemicu di `negative-scenario-catalog.md`, gunakan hasil scan prototype (field & validasi → VAL, pesan limit → BR, state error → NET, dst.).
5. Catat perilaku yang tidak terdokumentasi di **Gap Perilaku**.

Lalu lengkapi dengan `scenario-derivation-guide.md` (AC, BR, status, entry point, security, tracking). Pastikan:
- setiap PR **Must/Should** di scope punya ≥ 1 TC;
- setiap AC di PRD §12 punya ≥ 1 TC;
- setiap BR bernilai batas punya TC batas (tepat di batas dan melewati batas);
- setiap Edge Case punya TC Negative;
- setiap entry point dan setiap status/state penting punya TC.

### ③ Tulis test case

Tulis TC per Feature sesuai `writing-rules.md`: Scenario, Type (Positive/Negative), Priority, **Category** (wajib untuk Negative), **Flow**, **Audience**, Test Steps bernomor, Test Data, Expected Result bernomor (Negative: apa yang tidak terjadi + cara pulih), Ref, dan Note IT bila ada batasan environment.

### ④ Review dengan PM/QA

Tampilkan:
- **per flow**: langkah, jalur (P1 / A / N) dengan TC-nya, dan **Negative Matrix** (kategori Ya + TC, kategori Tidak + alasan)
- jumlah TC per sheet dan per Feature (Positive / Negative / Priority), dan Negative per kategori
- **Gap Perilaku** yang perlu diputuskan PM sebelum testing
- **coverage**: PR, AC, BR, Edge Case yang sudah dan belum ter-cover
- daftar TC ringkas (ID, Feature, Scenario, Type, Priority)
- `[cek PM]` dan `[cek label UI]`

```
✅ Review Test Case
  1️⃣ Sudah benar, generate dokumen UAT (.md + .xlsx)
  2️⃣ Ada koreksi (sebutkan)
```

### ⑤ Generate

1. Tulis `product-docs/<PROJECT-ID>-UAT_v0.1.md` persis mengikuti `testcase-template.md`.
2. Jalankan:
   ```bash
   python3 <skill-dir>/scripts/build_uat_xlsx.py product-docs/<PROJECT-ID>-UAT_v0.1.md --prd <path PRD .md>
   ```
   Script memvalidasi ID, Type, Priority, Category, Audience, kelengkapan langkah/hasil, indikasi kredensial di Test Data, coverage PR/AC/Edge Case terhadap PRD, serta **Flow Analysis**: setiap flow wajib punya P1 dengan TC, setiap jalur punya TC, ke-11 kategori Negative Matrix terisi (Ya + TC / Tidak + alasan), dan setiap TC Negative terhubung ke flow. Lalu membuat `.xlsx` form UAT + Traceability, Flow Coverage, dan Gap Perilaku. Perbaiki semua **ERROR** lalu jalankan ulang; tinjau **WARNING**.
3. Jalankan Self-Check (`grounding-rules.md` §4).
4. Pesan penutup:
   - path .md dan .xlsx
   - jumlah TC per sheet (Positive / Negative, High / Medium / Low)
   - coverage PR/AC/BR/Edge Case, dan per flow: jumlah jalur gagal + kategori Negative yang berlaku
   - **Gap Perilaku** yang harus diputuskan PM sebelum testing (ditampilkan ulang di chat)
   - `[cek PM]` / `[cek label UI]` yang masih terbuka
   - next step: QA menjalankan seluruh TC (SIT) → perbaikan bug → business user menjalankan UAT di sheet yang sama → isi Status (Okay / Not Okay), Tested Date, Tester → tanda tangan di Summary.

### ⑥ Rekap hasil (setelah testing)

Bila user meng-upload .xlsx yang sudah diisi tester:
```bash
python3 <skill-dir>/scripts/build_uat_xlsx.py --recap <file UAT terisi .xlsx>
```
Script menampilkan progres per sheet (Okay / Not Okay / belum dites), daftar TC **Not Okay** beserta Actual Result, Note, dan Note IT, serta TC yang belum dites. Sampaikan ringkasan, kelompokkan Not Okay per Feature, dan tawarkan untuk menyusunnya sebagai daftar bug (judul, langkah reproduksi dari Test Steps, expected vs actual). **Jangan** mengubah file hasil tester.

## Batasan

- Tidak menjalankan testing, tidak mengisi Status/Actual Result, dan tidak menandatangani.
- Tidak membuat automation test script atau test plan performa/security teknis (penetration test).
- Tidak mengubah PRD, HANDBACK, tiket, atau tracking plan.
