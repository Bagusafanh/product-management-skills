# UAT Template (.md, ikuti persis)

Nama file: `product-docs/<PROJECT-ID>-UAT_v<versi>.md`. `build_uat_xlsx.py` membaca format ini.

## Aturan format

- Frontmatter `form_*` = identitas form UAT (isi nomor dokumen/tanggal sesuai organisasi Anda, atau kosongkan).
- `## Informasi UAT`: tabel 2 kolom untuk sheet Summary (Date, Place, Record, Feature, Scope Feature, Last Test Date).
- `## Sheet · <Nama Sheet> · <KODE>`: satu sheet test case per aplikasi (nama ≤ 31 karakter, tanpa `[]:*?/\`).
- `### Feature · <Nama Feature>`: kelompok TC (kolom B, digabung vertikal di .xlsx).
- `#### <TC-ID> · <Scenario>`: satu test case.
- Field bullet tepat di bawah heading TC: `- **Type:**`, `- **Priority:**`, `- **Ref:**`, `- **Flow:**` (misalnya `FLOW-01 · P1` atau `FLOW-01 · langkah 2`), `- **Audience:**` (`QA+UAT` default / `QA` / `UAT`), **wajib untuk Negative** `- **Category:**` (VAL, BR, STATE, AUTH, DUP, NET, NAV, DATA, PAY, PERM, EXT), opsional `- **Note IT:**`.
- `## Flow Analysis`: satu `### FLOW-xx · <nama>` per flow, berisi `- **Sheet:**`, `- **Sumber:**`, `**Langkah:**`, tabel `**Jalur:**` (Path, Deskripsi, Type, TC) dan tabel `**Negative Matrix:**` (11 kategori: Kategori, Berlaku, TC, Alasan / Catatan). Ditulis **sebelum** sheet test case.
- `## Gap Perilaku`: perilaku yang belum ditentukan PRD/prototype (tabel #, Flow / TC, Pertanyaan, Usulan perilaku, PIC).
- Blok `**Test Steps:**`, `**Test Data:**`, `**Expected Result:**` diikuti daftar (bernomor untuk Steps dan Expected; bullet untuk Test Data).
- Bagian lain (`## Coverage`, `## Open Questions`, `## Version History`) diabaikan script.
- Kode Path: `P1` happy path (wajib), `A1..` alternatif sukses, `N1..` jalur gagal end-to-end dengan pemulihan.

````markdown
---
form_no: "UAT-<PROJECT-ID>"
form_title: "FORM USER ACCEPTANCE TESTING (UAT)"
form_effective: ""
form_review: ""
---

# UAT — <Project Name>

*Project ID: <PROJECT-ID> · Sumber: PRD <versi>, HANDBACK <tanggal / Tidak ada>, TICKETS <versi / Tidak ada>, TRACKING-PLAN <versi / Tidak ada> · Disusun via skill uat-testcase-docs.*

## Informasi UAT

| Field | Value |
|---|---|
| Date | <DD Bulan YYYY / [TBD]> |
| Place | <lokasi / [TBD]> |
| Record |  |
| Feature | <nama inisiatif / aplikasi> |
| Scope Feature | <Semua fitur MVP sesuai PRD vX> |
| Last Test Date |  |

## Flow Analysis

### FLOW-01 · <Nama flow>

- **Sheet:** <Nama Aplikasi>
- **Sumber:** <PRD §7.1, HB §5 DEMO-01, prototype flow `<id>`>

**Langkah:**
1. <SCR-xx nama layar> → <aksi / label tombol>
2. <...>

**Jalur:**

| Path | Deskripsi | Type | TC |
|---|---|---|---|
| P1 | Happy path: <ringkas> | Positive | TC-<KODE>-001 |
| A1 | <cabang alternatif yang tetap sukses> | Positive | TC-<KODE>-00x |
| N1 | <gagal di langkah x → pemulihan> | Negative | TC-<KODE>-00x |

**Negative Matrix:**

| Kategori | Berlaku | TC | Alasan / Catatan |
|---|---|---|---|
| VAL · Validasi input | <Ya/Tidak> | <TC-ID, ...> | <alasan bila Tidak> |
| BR · Business rule & batas | <Ya/Tidak> | | |
| STATE · Status & perubahan data | <Ya/Tidak> | | |
| AUTH · Sesi & hak akses | <Ya/Tidak> | | |
| DUP · Duplikasi & double submit | <Ya/Tidak> | | |
| NET · Jaringan & error sistem | <Ya/Tidak> | | |
| NAV · Interupsi & navigasi | <Ya/Tidak> | | |
| DATA · Data kosong & ekstrem | <Ya/Tidak> | | |
| PAY · Uang, poin & voucher | <Ya/Tidak> | | |
| PERM · Izin perangkat | <Ya/Tidak> | | |
| EXT · Integrasi pihak ketiga | <Ya/Tidak> | | |

## Sheet · <Nama Aplikasi> · <KODE>

### Feature · <Nama Feature>

#### TC-<KODE>-001 · <Scenario>

- **Type:** Positive
- **Priority:** High
- **Ref:** <PR-001, AC PR-001, SCR-01, ELM-01-02, ST-03>
- **Flow:** FLOW-01 · P1
- **Audience:** QA+UAT

**Test Steps:**
1. <posisi/prasyarat awal>
2. <aksi>
3. <aksi>

**Test Data:**
- <kondisi data>

**Expected Result:**
1. <hasil yang bisa diamati>
2. Tidak ada error saat <aksi>

#### TC-<KODE>-002 · <Scenario Negative>

- **Type:** Negative
- **Priority:** High
- **Category:** <BR>
- **Ref:** <EC-1, BR-002, STATE-01-02>
- **Flow:** FLOW-01 · N1
- **Audience:** QA+UAT
- **Note IT:** <batasan environment, opsional>

**Test Steps:**
1. <...>

**Test Data:**
- <...>

**Expected Result:**
1. <apa yang tidak terjadi: data tidak tersimpan / poin tidak berkurang>
2. <pemulihan: pesan + bisa mencoba lagi>

## Gap Perilaku

| # | Flow / TC | Pertanyaan | Usulan perilaku | PIC |
|---|---|---|---|---|
| 1 | <FLOW-01 / TC-ID> | <perilaku yang belum disebut PRD/prototype> | <usulan> | <PM> |

## Coverage

| Sumber | ID | TC | Status |
|---|---|---|---|
| PR | PR-001 | TC-<KODE>-001 | Covered |

## Open Questions

| # | Pertanyaan | Terkait | PIC |
|---|---|---|---|
| 1 | <[cek PM] / [cek label UI]> | <TC-ID> | <PM / Design / QA> |

## Version History

| Versi | Tanggal | Perubahan | Oleh |
|---|---|---|---|
| v0.1 | <DD Bulan YYYY> | Draft awal dari PRD <versi> | <PM/QA> |
````
