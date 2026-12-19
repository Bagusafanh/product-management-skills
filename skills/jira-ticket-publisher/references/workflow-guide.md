# Workflow Guide — 11 fase

Setiap fase punya **gerbang keluar**. Jangan lanjut ke fase berikutnya bila gerbangnya belum terpenuhi.

## Phase 01 — Intake

1. Cari sumber (urutan prioritas):
   1. `<PROJECT-ID>-TICKETS_v<versi>.md` dari `ticket-breakdown-docs` (paling lengkap: User Story, AC, Checklist, Notes);
   2. `.xlsx` (sheet **Tickets**) atau `.csv` dari skill yang sama;
   3. data tiket terstruktur di percakapan;
   4. manifest publish sebelumnya (untuk RESUME/VERIFY).
2. **Versi otoritatif.** Bila ada beberapa file/versi: pilih versi tertinggi yang statusnya disetujui; bila .md dan .csv/.xlsx versi sama berbeda isi → tampilkan perbedaannya dan minta user memilih. **Jangan menggabungkan versi diam-diam.**
3. Catat: file sumber, versi, Project Name, Project ID, jumlah Epic/Story/Subtask, status approval tiket (dari header dokumen atau konfirmasi user), target Jira project bila disebut.
4. Normalisasi ke model tiket (`hierarchy-rules.md` §1). Bila shell tersedia:
   ```bash
   python3 <skill-dir>/scripts/normalize_tickets.py <file-sumber> --out <folder>/_jtp-normalized.json
   ```
5. Validasi struktur sumber (`validation-rules.md` §1).

**Gerbang:** sumber otoritatif jelas, hierarki valid, tidak ada ERROR struktur. Status tiket belum disetujui → WARNING, minta konfirmasi user bahwa tiket boleh dipublish.

## Phase 02 — Connection Discovery

Ikuti `mcp-integration-guide.md`. Hasil: daftar kemampuan (tersedia / tidak) + site + project yang bisa diakses + indikasi izin.

**Gerbang:** kemampuan wajib tersedia dan minimal satu site + project bisa diakses. Bila tidak → laporkan, tawarkan fallback CSV, berhenti.

## Phase 03 — Jira Project Discovery

Ikuti `jira-project-discovery.md`. Bila >1 site atau >1 project relevan → minta user memilih; **jangan memilih sendiri**. Konfirmasi project key secara eksplisit.

**Gerbang:** project dikonfirmasi user; issue type untuk 3 level hierarki ditemukan; field wajib per issue type diketahui (atau keterbatasannya dicatat).

## Phase 04 — Field Mapping

Ikuti `field-mapping-guide.md`. Isi `templates/field-mapping-template.json` dan tampilkan tabel mapping. Simpan konfigurasi project di `templates/jira-project-config.json` (salinan per project) bila lingkungan bisa menulis file.

**Gerbang:** setiap field sumber punya tujuan atau keputusan "tidak dikirim + alasan"; setiap field wajib Jira punya sumber nilai.

## Phase 05 — Validation

Jalankan semua cek di `validation-rules.md` §2. Klasifikasikan ERROR / WARNING / INFO.

**Gerbang:** 0 ERROR untuk tiket yang akan dipublish. Tiket dengan ERROR bisa dikeluarkan dari scope atas pilihan user.

## Phase 06 — Duplicate Prevention

Ikuti `duplicate-prevention.md`. Setiap tiket mendapat status rencana: `CREATE`, `EXISTS` (pakai key yang ada), `CONFLICT`, `SKIP`, `BLOCKED`.

**Gerbang:** semua tiket dalam scope punya status rencana; tidak ada `CREATE` untuk tiket yang pencarian duplikatnya gagal.

## Phase 07 — Dry Run

Isi `templates/dry-run-template.md`. **Tidak ada operasi write.** Hitung **plan hash** (`approval-rules.md` §2).

## Phase 08 — Approval Gate

Tampilkan `templates/approval-template.md` dengan 5 pilihan. Catat jawaban user dan plan hash di manifest.

## Phase 09 — Publishing

Ikuti `publishing-rules.md` dan `error-handling.md`. Perbarui manifest setelah **setiap** operasi write.

## Phase 10 — Post-Publish Verification

Ikuti `verification-checklist.md`. Issue hanya berstatus `verified` bila baca-ulang berhasil dan semua cek lolos.

## Phase 11 — Publishing Report

Isi `templates/publish-report-template.md` + manifest final. Tampilkan ringkasan di chat: jumlah created/existing/skipped/failed/verified, tabel Source ID → Jira key + link, error, warning, langkah pemulihan.

## Mode → fase

| Mode | Fase yang dijalankan |
|---|---|
| DISCOVERY | 02, 03 |
| VALIDATE | 01–05 |
| DRY_RUN | 01–07 (default; berhenti di 08) |
| PUBLISH | 01–11 (write hanya setelah 08) |
| VERIFY | 01 (manifest), 02, 10, 11 |
| RESUME | 01 (manifest + sumber), 02–08 untuk sisa tiket, 09–11 |
