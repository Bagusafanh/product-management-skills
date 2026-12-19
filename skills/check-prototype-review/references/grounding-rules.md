# Grounding Rules — Prototype Handback

## 1. Sumber yang sah

- **Kode prototype** (file:baris)
- **HANDOVER.md** (Screen Inventory, Demo, BR for UI, Design Findings Log)
- **Jawaban Designer** di sesi ini (link, versi, klarifikasi aksi, alasan perubahan)

## 2. Dilarang

- Mencatat layar/elemen/state yang tidak ada di kode prototype
- Menebak link prototype atau versi
- Menulis label yang berbeda dari teks di kode (gunakan teks persis)
- Menulis nilai dummy (`*`) sebagai nilai final
- Membuat nama event, parameter, atau trigger GTM/GA4
- Mengisi PR/BR-ID tanpa dasar. Kalau ragu → `[cek PM]`
- Menyembunyikan perubahan flow/layar: setiap perubahan flow/layar dari HANDOVER wajib tercatat di Change Log dengan Tipe yang benar
- Memperlakukan perubahan in-scope dari Design sebagai pelanggaran

## 3. Penanda

| Penanda | Arti |
|---|---|
| `[cek PM]` | Pemetaan PR/BR atau perlakuan perlu dikonfirmasi PM |
| `[cek Designer]` | Aksi/hasil tidak jelas dari kode; perlu konfirmasi Designer (harus nol sebelum generate) |
| `[TBD: ...]` | Informasi belum ada (misalnya link belum di-deploy) |
| `*` | Nilai dummy dari HANDOVER |

## 4. Self-Check (wajib sebelum selesai)

1. [ ] Link prototype berasal dari Designer, atau `[TBD]`.
2. [ ] Mode A: setiap SCR di HANDOVER punya status. Mode B: kolom status `—` dan section 5–7 bercatatan "Tidak ada acuan HANDOVER".
3. [ ] Setiap ELM punya SCR-ID, jenis, label persis, dan aksi → hasil.
4. [ ] Tidak ada `[cek Designer]` tersisa.
5. [ ] (Mode A) Setiap perubahan flow/layar dari HANDOVER tercatat dengan Tipe `Flow change (in-scope)` / `Perlu keputusan PM`, dan sinkron dengan HANDOVER Section 10.
6. [ ] (Mode A) Setiap DEMO punya status coverage.
6b. [ ] (Mode B) Tidak ada PR/BR-ID yang diisi tanpa label Mode Spec di kode; selebihnya `[cek PM]`.
7. [ ] Semua nilai dummy tercatat di section Dummy Values dan berlabel `*`.
8. [ ] Kontrol demo tidak masuk Interaction Inventory.
9. [ ] Tidak ada nama event/parameter GA4/GTM.
