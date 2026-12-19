# PROJECT-SUMMARY Template — untuk sistem project intake organisasi

Nama file: `product-docs/<PROJECT-ID>-PROJECT-SUMMARY.md`. Dibuat setiap kali PRD di-generate atau direvisi.

Tujuan: 7 field yang bisa **langsung di-copy-paste** ke sistem project intake internal organisasi. Karena itu:
- setiap field ditulis sebagai **teks biasa** (paragraf pendek atau bullet sederhana), **tanpa tabel**, tanpa ID internal (PR-/BR-/UR-), dan tanpa istilah yang hanya dipahami tim Product;
- ringkas: idealnya 2–5 kalimat atau maksimal ±6 bullet per field;
- semua isi diambil dari URS/PRD, kecuali field 6 yang diisi PM.

## Pemetaan sumber

| # | Field | Sumber | Aturan |
|---|---|---|---|
| 1 | Initiative Name | Header *Project Name* | Persis sama dengan URS/PRD |
| 2 | Objective Summary | PRD §1 Executive Summary, §3 Objective, §4 metrik lagging | Tujuan + target terukur (baseline → target, timeframe) |
| 3 | Current Condition / Problem | URS §2 Problem Statement, §4 AS-IS (atau PRD §2) | Masalah, siapa yang terdampak, bukti/angka |
| 4 | Expected Deliverables | PRD §6 Scope In, §8 Feature Requirements, §15 Release Strategy | Bullet per kelompok deliverable (misalnya fitur di app, modul CMS, integrasi dengan produk lain, laporan). Sebut fase bila ada (MVP / fase 2) |
| 5 | Expected Benefits | URS §7 Expected Business Outcome, PRD §4 Success Metrics, URS §5 TO-BE | Pisahkan benefit bisnis dan benefit user. Angka hanya bila ada di dokumen |
| 6 | Strategic Alignment | **Input PM** (ditanyakan di Phase ⑤) | Tulis sesuai jawaban PM, hanya dirapikan bahasanya. **Jangan pernah mengarang** strategi, pilar, atau OKR. Kalau PM belum menjawab → `[TBD: diisi PM]` |
| 7 | Technical Requirement (ringkas) | PRD §5 platform, §7.2 Cross-system Flow, §14 Dependencies, PRD/URS data & consent, Lampiran B (SRS), Lampiran A (pertanyaan teknis) | High-level saja: platform, sistem/produk yang terlibat, integrasi, kebutuhan data & keamanan, perlu SRS atau tidak, jumlah pertanyaan teknis yang masih terbuka. **Tanpa** arsitektur, API, atau database |

## Template

````markdown
# Project Summary — <Project Name>

> Ringkasan untuk sistem project intake organisasi. Sumber: <URS ID> <versi> · <PRD ID> <versi>. Dibuat: <DD Bulan YYYY>.
> Salin isi setiap field apa adanya. Bagian bertanda [TBD] perlu dilengkapi sebelum submit.

## 1. Initiative Name
<Project Name>

## 2. Objective Summary
<2–4 kalimat: tujuan inisiatif, untuk siapa, dan target terukur.>

## 3. Current Condition / Problem
<2–4 kalimat: kondisi saat ini, masalah utama, dan bukti/angka.>

## 4. Expected Deliverables
- <deliverable 1>
- <deliverable 2>
- <...>
<Opsional: 1 kalimat tahapan rilis.>

## 5. Expected Benefits
Bisnis:
- <benefit + angka bila ada>
User:
- <benefit>

## 6. Strategic Alignment
<Jawaban PM / [TBD: diisi PM]>

## 7. Technical Requirement (ringkas)
- Platform: <...>
- Sistem/produk terlibat & integrasi: <...>
- Data & keamanan: <...>
- Dokumen teknis lanjutan: <SRS diperlukan / tidak> — <alasan singkat>
- Catatan: <n> pertanyaan teknis masih menunggu jawaban Engineering
````
