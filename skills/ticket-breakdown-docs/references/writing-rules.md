# Writing Rules — tiket

## 1. Judul

| Tipe | Format | Contoh |
|---|---|---|
| Epic | `<Project Name>` | `Program Reward Streak` |
| Story fitur | `<Kata kerja> <objek>` dari sudut pandang user, singkat | `Tukar poin menjadi voucher` |
| Story aktivitas | `[PM] ...` / `[Design] ...` / `[QA] ...` / `[CMS] ...` | `[PM] Discovery, dokumentasi & delivery` |
| Subtask | `[Role] <pekerjaan spesifik>` | `[BE] Validasi saldo & proses penukaran poin` |

Judul maksimal ±80 karakter (batas keras 255). Tanpa ID PR/BR di judul; ID ditulis di field Links.

## 2. User story (story fitur)

```
As a <user group dari PRD §5>,
I want <kemampuan>,
so that <manfaat / tujuan yang menjawab problem>.
```

- `As a` memakai user group yang tertulis di PRD, bukan "user" generik bila PRD lebih spesifik.
- `I want` menyebut kemampuan, bukan solusi teknis.
- `so that` menyebut manfaat bagi user atau bisnis dari PRD §2–§3.

## 3. Acceptance Criteria

Format Given-When-Then, satu kriteria per baris, diberi nomor:

```
AC1. Given <kondisi awal>, when <aksi user>, then <hasil yang bisa diamati>.
```

- Ambil dari PRD §12; tambahkan dari Business Rules §9 (nilai batas), Edge Cases §11, dan States HANDBACK §4.
- Minimal: 1 AC jalur sukses + 1 AC jalur gagal/batas untuk setiap flow yang punya kemungkinan gagal.
- Nilai yang belum final ditulis dengan BR-ID: `then poin berkurang sesuai BR-004 [TBD]`. Jangan memakai nilai dummy prototype.
- AC harus bisa diuji QA: hindari kata "cepat", "mudah", "user-friendly" tanpa ukuran.

## 4. Deskripsi subtask

- Kalimat kebutuhan, bukan instruksi implementasi: ✅ "Menyediakan data saldo poin terbaru untuk layar SCR-02" · ❌ "Buat endpoint GET /points".
- Rujuk ID sumber (PR, BR, SCR, ELM, EV) agar Engineering bisa menelusur.
- Bullet checklist untuk pekerjaan yang bisa dicentang.

## 5. Definition of Done (default, bisa disesuaikan PM)

| Role | DoD |
|---|---|
| BE | Logika sesuai BR, error case tertangani, unit test lulus, siap diintegrasikan FE, deploy ke environment test |
| FE Web / FE App | Semua layar & states sesuai desain, terintegrasi BE, event tracking terpasang, lolos design review, deploy ke environment test |
| QA | Semua skenario dari AC dijalankan, bug dilaporkan & di-retest, regresi terkait lulus, tracking terverifikasi |

DoD ditulis sekali di bagian Konvensi dokumen tiket, tidak diulang di setiap subtask kecuali ada tambahan khusus.

## 6. Label

Label default (huruf kecil, tanpa spasi): `<project-slug>`, role (`backend`, `frontend-web`, `frontend-app`, `qa`, `pm`, `design`), dan fase (`mvp`, `phase-2`).

## 7. Priority

Turunkan dari prioritas PR: Must → `High`, Should → `Medium`, Could → `Low`. Story aktivitas: `Medium`. Subtask mengikuti story-nya.
