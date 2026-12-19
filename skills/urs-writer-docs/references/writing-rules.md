# Writing Rules: User Requirements

## Format UR

| Kolom | Aturan |
|---|---|
| UR-ID | `UR-001`, `UR-002`, dst. Berurutan, tidak pernah dipakai ulang. Saat revisi, UR yang dihapus ditandai *Deleted*, nomornya tidak dipakai lagi. |
| User Group | Harus terdaftar di tabel 6.1 User Groups |
| Requirement | Pola: "**<User group> membutuhkan / perlu <kemampuan / kondisi> [agar <tujuan>]**." |
| Priority | MoSCoW: Must / Should / Could / Won't (fase ini) |
| Acceptance Indicator | Cara bisnis menilai kebutuhan ini terpenuhi: observable, dari sisi bisnis/user, bukan test case teknis |
| Source | `Discovery` atau `Usulan – dikonfirmasi` (lihat grounding-rules) |

## Kualitas requirement (cek setiap UR)

| Kriteria | ✅ Baik | ❌ Hindari |
|---|---|---|
| Solution-neutral | "User membutuhkan dorongan untuk kembali secara rutin" | "Sistem menampilkan badge dan streak" |
| Satu kebutuhan per UR | Pisahkan bila ada "dan" untuk dua kebutuhan berbeda | "User bisa X dan admin bisa Y" |
| Terukur / dapat diverifikasi | Acceptance indicator jelas | "User merasa senang" |
| Tanpa kata kabur | "dalam 1 hari kerja" | "cepat", "mudah", "real-time" |
| Dari perspektif user/bisnis | "Tim bisnis perlu memantau partisipasi" | "Database menyimpan log" |
| Tertelusur | Ada Source | UR tanpa asal |

## Gaya penulisan

- Bahasa Indonesia baku dan ringkas; istilah Product dalam bahasa Inggris boleh (MAU, retention, funnel).
- Kalimat aktif, hindari paragraf panjang. Gunakan tabel untuk data yang bisa dibandingkan.
- Problem Statement: 2–4 kalimat (siapa, masalah, bukti, dampak).
- Target dokumen: sekitar 2–4 halaman Word.
- Solusi atau ide fitur dari user → **Lampiran A**, bukan di UR.
