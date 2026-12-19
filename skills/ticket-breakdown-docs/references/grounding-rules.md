# Grounding Rules — tiket

Tujuan: setiap tiket bisa ditelusuri ke dokumen sumber, sehingga tidak ada pekerjaan "siluman" atau requirement yang hilang.

## 1. Kode sumber

| Kode | Arti |
|---|---|
| `PRD §x` | PRD section x (sebut PR / BR / AC / Edge Case) |
| `HB §x` | PROTOTYPE-HANDBACK section x (SCR / ELM / ST / DF) |
| `HO §x` | HANDOVER section x (dipakai bila HANDBACK tidak ada) |
| `TP EV-xx` | Tracking plan, event tertentu |
| `U` | Jawaban user di putaran tertentu |
| `[TBD]` | Belum diputuskan; masuk Open Questions |

## 2. Yang dilarang

- Story atau subtask tanpa sumber PR / aktivitas standar yang disetujui.
- Fitur di Scope Out PRD, atau Design Finding yang belum diputuskan, dijadikan tiket.
- Nilai dummy prototype (bertanda `*`) ditulis sebagai nilai final di AC atau subtask.
- Desain API, skema database, nama tabel, library, atau framework yang tidak tertulis di PRD.
- Story point, estimasi, nama assignee, tanggal, atau sprint.
- Menyatakan PR `Covered` padahal tidak ada story yang mencantumkannya di Links.

## 3. Source log (working file)

```
| Item | Isi | Source |
|---|---|---|
| ST-03 Tukar poin menjadi voucher | Flow penukaran | PRD §7.1 Flow 2, PR-003, PR-004 |
| ST-03 AC3 | Saldo tidak cukup | PRD §11 #2, HB §4 ST-04-02 |
| ST-03-FEA | Hanya App | PRD §5 platform, U – Putaran 1 |
| ST-04 tanpa BE | Data sudah tersedia | U – Putaran 2 |
```

## 4. Self-check sebelum generate

1. [ ] Ada tepat 1 Epic; setiap Story punya parent Epic; setiap Subtask punya parent Story.
2. [ ] Setiap PR Must/Should di fase rilis tercakup ≥ 1 story fitur (atau Deferred dengan alasan).
3. [ ] Setiap story fitur punya user story lengkap dan ≥ 1 AC Given-When-Then, termasuk jalur gagal bila relevan.
4. [ ] Setiap story fitur punya subtask QA; FE Web/FE App sesuai platform rilis; BE ada atau alasan ketiadaannya ditulis.
5. [ ] Subtask FE dan QA mencantumkan SCR (dan event tracking bila tracking plan ada).
6. [ ] Tidak ada nilai dummy, desain teknis karangan, atau estimasi.
7. [ ] Design Findings yang belum diputuskan ada di Open Questions, bukan tiket.
8. [ ] Semua `[TBD]` ada di Open Questions.
9. [ ] `build_tickets.py` berjalan tanpa ERROR.
