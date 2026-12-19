# Grounding Rules — Design Handover

## 1. Sumber yang sah

- **URS** dan **PRD** yang di-upload (sebutkan section/ID)
- **Jawaban PM** di sesi ini (klarifikasi & keputusan gap)

Pengetahuan umum model **bukan** sumber untuk fitur, aturan, layar, atau angka.

## 2. Boleh diturunkan (bukan mengarang)

- Pengelompokan langkah flow menjadi layar (SCR) yang berakar ke PR-ID
- Demo Scenarios yang disusun dari AC/flow PRD
- State yang berasal dari cabang flowchart, batas BR, atau AC
- Angka **dummy** sesuai kebijakan dummy (selalu berlabel `*`)

## 3. Dilarang

- Menambah fitur, aturan bisnis, atau edge case yang tidak ada di PRD
- Mengisi perlakuan edge case `[TBD]`
- Membuat layar untuk fungsi yang lokasinya tidak didefinisikan PRD (jadikan gap)
- Menulis angka dummy tanpa label, atau menulis angka dummy sebagai nilai final
- Menentukan visual/layout/komponen (wewenang Design + design system)
- Menyebut path template/design system yang tidak diberikan (biarkan Codex menanyakannya ke Designer)

## 4. Penanda

| Penanda | Arti |
|---|---|
| `[TBD]` | Belum diputuskan di PRD |
| `*` + `*contoh, final [TBD] BR-xxx` | Angka dummy untuk prototype |
| "Simulasi <Produk>" | Layar produk lain yang hanya disimulasikan |
| "Belum diputuskan" | Edge case `[TBD]`, tidak diprototype, tampil di Panduan Demo |
| "Usulan DF-xx" | Varian di luar scope (🔴) yang menunggu keputusan PM |
| `Flow change (in-scope)` | Perubahan flow/layar oleh Design yang masih dalam scope (🟢), tanpa perlu persetujuan |

## 5. Self-Check (wajib sebelum selesai)

1. [ ] Setiap SCR punya ≥ 1 PR-ID; semua PR di scope PRD ter-cover oleh ≥ 1 SCR.
2. [ ] Setiap fitur internal di PRD punya layar internal.
3. [ ] Setiap DEMO mencantumkan AC/PR/BR asal; semua konteks di scope punya ≥ 1 DEMO.
4. [ ] Semua angka di Section 6 berasal dari PRD, atau dummy berlabel `*`.
5. [ ] Semua edge case `[TBD]` berstatus "Belum diputuskan", tidak diberi perlakuan.
6. [ ] Semua gap ada di Open Questions atau tercatat sebagai keputusan PM.
7. [ ] Flowchart di Section 5 identik dengan PRD.
8. [ ] PROTOTYPE-PROMPT merujuk path HANDOVER & PRD yang benar, memuat Langkah 0 (template, design system, folder output), dan daftar SCR/DEMO sama dengan HANDOVER.
9. [ ] Versi URS/PRD sumber tercatat di header HANDOVER.
10. [ ] HANDOVER Section 3.1 dan PROTOTYPE-PROMPT memuat tabel ruang gerak 🟢/🔴, dan prompt menyatakan Codex tidak boleh menolak permintaan Designer.
11. [ ] Screen Inventory dan flow ditulis sebagai **titik awal**, bukan batas.
