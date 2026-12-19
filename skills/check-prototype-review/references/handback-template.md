# PROTOTYPE-HANDBACK Template (ikuti persis)

Nama file: `<PROJECT-ID>-PROTOTYPE-HANDBACK.md`. Jangan menghapus section. Kalau kosong, tulis "Tidak ada."

````markdown
# Prototype Handback — <Project Name>

| Field | Value |
|---|---|
| Document ID | <PROJECT-ID>-PROTOTYPE-HANDBACK |
| Project ID | <PROJECT-ID> |
| Prototype Link | <URL / [TBD: link prototype]> |
| Prototype Version | <commit / tag / tanggal> |
| Source HANDOVER | <PROJECT-ID>-HANDOVER (tanggal) / Tidak ada (Mode B) |
| Source PRD | <PRD ID> <versi> / Tidak diketahui |
| Designer | <nama> |
| Date | <DD Bulan YYYY> |
| Mode | <A — Prototype + HANDOVER / B — Prototype saja> |
| Prepared via | skill check-prototype-review |

## 1. Ringkasan

| Item | Jumlah |
|---|---|
| Layar | <n> (Sesuai <a> · Diubah <b> · Baru in-scope <c> · Baru perlu keputusan PM <d> · Tidak dibuat <e>) |
| Interaksi (ELM) | <n> |
| State (ST) | <n> |
| Demo berjalan | <x>/<y> |
| Flow change (in-scope) — info | <n> |
| Perlu keputusan PM | <n> |
| Item `[cek PM]` | <n> |

**Perlu perhatian PM:** <maks 3 poin>

## 2. Final Screen Inventory

| SCR-ID | Layar | Platform | Status vs HANDOVER | Catatan / DF |
|---|---|---|---|---|
| SCR-01 | <...> | <App/CMS/Simulasi X> | <Sesuai / Diubah (design) / Baru (in-scope) / Baru (DF, perlu keputusan PM) / Tidak dibuat> | <...> |

## 3. Interaction Inventory

| ELM-ID | SCR | Jenis | Label (persis) | Aksi → Hasil | Kondisi | PR / BR | DEMO |
|---|---|---|---|---|---|---|---|
| ELM-01-01 | SCR-01 | <Button/Link/Input/Toggle/Tab/Gesture> | "<teks>" | <Tap → SCR-02 / state berubah> | <selalu / bila ...> | <PR/BR / [cek PM]> | <DEMO-xx> |

## 4. States

| ST-ID | SCR | State | Pemicu | Tampilan ringkas | PR / BR |
|---|---|---|---|---|---|
| ST-01-01 | SCR-01 | <Sukses/Gagal/Kosong/Batas/Loading/Disabled> | <...> | <pesan/elemen yang muncul> | <...> |

## 5. Demo Coverage

| DEMO-ID | Status | Catatan |
|---|---|---|
| DEMO-01 | <Berjalan / Sebagian / Tidak> | <...> |

## 6. Change Log (Flow Changes & Design Findings)

*Sinkron dengan HANDOVER Section 10. `Flow change (in-scope)` = info untuk menyelaraskan PRD & tracking (tanpa persetujuan). `Perlu keputusan PM` = menunggu keputusan.*

| DF-ID | Tipe | Perubahan / temuan | Dampak ke (SCR/PR/BR/Flow) | Ditampilkan di prototype? | Status |
|---|---|---|---|---|---|
| DF-01 | <Flow change (in-scope) / Perlu keputusan PM> | <...> | <...> | <Ya / Ya, varian toggle "Usulan DF-01"> | <Info / Usulan → PM> |

## 7. Dummy Values

| BR-ID | Nilai dummy di prototype | Layar | Berlabel `*`? |
|---|---|---|---|
| <BR> | <nilai*> | <SCR> | <Ya / Tidak> |

## 8. Kontrol Demo

| Kontrol | Ada? | Catatan |
|---|---|---|
| Mode Spec | <Ya/Tidak> | <...> |
| Panduan Demo (+ "Belum diputuskan") | <Ya/Tidak> | <...> |
| Reset Demo | <Ya/Tidak> | <...> |

## 9. Not Built / Known Gaps

| # | Item | Alasan |
|---|---|---|
| 1 | <...> | <...> |

## 10. Catatan untuk PM

| # | Pertanyaan / catatan | Terkait |
|---|---|---|
| 1 | <termasuk semua item [cek PM]> | <ELM/SCR/DF> |
````
