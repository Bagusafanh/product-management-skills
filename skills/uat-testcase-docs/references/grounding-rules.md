# Grounding Rules — test case

Tujuan: setiap test case menguji perilaku yang **memang dijanjikan** dokumen sumber, sehingga hasil Okay/Not Okay bisa dipertanggungjawabkan.

## 1. Kode sumber

| Kode | Arti |
|---|---|
| `PRD §x` | PRD section x (PR / AC / BR / Edge Case / Security) |
| `HB §x` | PROTOTYPE-HANDBACK (SCR / ELM / STATE / DEMO / DF) |
| `TK ST-xx` | TICKETS, story tertentu |
| `TP EV-xx` | TRACKING-PLAN, event tertentu |
| `U` | Jawaban user |
| `[cek PM]` | Perilaku belum diputuskan di PRD |
| `[cek label UI]` | Label UI belum pasti (HANDBACK tidak ada / berbeda) |
| `PROTO file:baris` | Temuan `scan_prototype.py` (field, validasi, pesan, state) |

## 2. Yang dilarang

- TC untuk fitur di Out-of-Scope atau Design Finding yang belum disetujui.
- Expected Result yang mengarang angka, pesan error, atau perilaku yang tidak ada di PRD/HANDBACK (pakai bahasa umum + `[cek PM]`).
- Nilai dummy prototype (`*`) sebagai nilai pasti.
- Kredensial, OTP, atau data pribadi asli di Test Data.
- Mengisi kolom hasil testing (Actual Result, Status, Tested Date, Tester).
- Mengisi angka rekap Summary secara manual.

## 3. Source log (working file)

```
| TC | Isi | Source |
|---|---|---|
| TC-APP-012 | Checkout dari detail produk | PRD §8 PR-005, §12 AC PR-005, HB §3 ELM-03-04 |
| TC-APP-020 | Poin tidak cukup | PRD §11 EC-2, HB §4 STATE-05-02 |
| TC-APP-027 | Event purchase terkirim | TP EV-07 |
```

## 4. Self-check sebelum generate

1. [ ] Setiap PR Must/Should di scope punya ≥ 1 TC; setiap AC PRD §12 punya ≥ 1 TC.
2. [ ] Setiap Edge Case punya TC Negative; setiap BR batas punya TC batas.
3. [ ] Setiap Feature yang bisa gagal punya ≥ 1 Negative.
4. [ ] Setiap entry point dan status penting dari HANDBACK punya TC.
5. [ ] Label UI sesuai HANDBACK; yang belum pasti ditandai `[cek label UI]`.
6. [ ] Tidak ada kredensial/PII asli; tidak ada nilai dummy sebagai nilai pasti.
7. [ ] ID berurutan per sheet; Type dan Priority valid.
8. [ ] Kolom hasil kosong; Summary memakai formula.
9. [ ] Semua `[cek PM]` / `[cek label UI]` tercatat di Open Questions dokumen .md.
10. [ ] Setiap flow: P1 happy path, jalur untuk setiap cabang keputusan & skenario prototype, minimal 1 jalur gagal end-to-end dengan pemulihan.
11. [ ] Negative Matrix setiap flow meninjau ke-11 kategori (Ya + TC / Tidak + alasan yang bisa diperiksa).
12. [ ] Setiap TC Negative punya Category dan terhubung ke flow; Expected Result menyebut yang tidak terjadi + pemulihan.
13. [ ] Perilaku yang tidak terdokumentasi tercatat di Gap Perilaku (bukan dikarang).
14. [ ] `build_uat_xlsx.py` berjalan tanpa ERROR.
