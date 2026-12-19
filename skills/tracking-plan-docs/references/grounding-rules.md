# Grounding Rules — tracking plan

Tujuan: setiap event, parameter, dan klaim coverage bisa ditelusuri ke HANDBACK, PRD, atau jawaban user.

## 1. Kode sumber

| Kode | Arti |
|---|---|
| `HB §x` | PROTOTYPE-HANDBACK section x (sebut ELM/ST/SCR-ID) |
| `PRD §x` | PRD section x (sebut metrik / PR / BR) |
| `U` | Jawaban user di putaran tertentu |
| `C` | Usulan Claude yang sudah dikonfirmasi user |
| `[cek PM]` | Belum pasti; perlu keputusan PM |

## 2. Yang dilarang

- Membuat event untuk layar, tombol, atau state yang tidak ada di HANDBACK.
- Mengarang metrik, target, atau baseline yang tidak ada di PRD.
- Menulis nilai enum parameter yang tidak bisa dilacak ke prototype/PRD (gunakan `[cek PM]`).
- Menulis Measurement ID, Container ID, atau nama property GA4/GTM yang tidak diberikan user (gunakan `[TBD]`).
- Mengirim PII apa pun sebagai parameter atau user property.
- Menyatakan metrik `Covered` padahal salah satu event pembilang/penyebutnya tidak ada.

## 3. Source log (working file)

```
| Item | Isi | Source |
|---|---|---|
| EV-03 reward_redeemed | Hasil sukses penukaran | HB §3 ELM-04-02, HB §4 ST-04-01 |
| reward_type enum | voucher, merchandise | HB §3 (2 jenis reward di SCR-04) |
| Metrik redemption rate | Rumus disetujui | PRD §4, U – Putaran 2 |
| error_type enum | insufficient_points, network | HB §4 ST-04-02, [cek PM] untuk network |
```

## 4. Self-check sebelum generate

1. [ ] Setiap event punya Sumber (ELM/ST/SCR atau metrik PRD).
2. [ ] Setiap metrik PRD punya status Coverage; semua `Gap` dijelaskan.
3. [ ] Setiap ELM dan ST di HANDBACK muncul di Event Catalog (sebagai sumber) **atau** di Not Tracked.
4. [ ] Kontrol demo tidak di-track.
5. [ ] Nama event/parameter lolos `build_xlsx.py` tanpa ERROR.
6. [ ] Tidak ada nama event yang memuat teks UI, nama layar, atau nilai.
7. [ ] Tidak ada parameter PII.
8. [ ] Setiap event non-Auto punya spec dataLayer, trigger, dan tag GTM; setiap parameter custom punya DLV.
9. [ ] Nilai dummy ditandai `*`; ID GA4/GTM yang tidak diberikan ditulis `[TBD]`.
10. [ ] Semua `[cek PM]` muncul di section Open Questions.
