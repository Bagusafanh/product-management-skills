# Writing Rules — PRD

## ID

| ID | Format | Aturan |
|---|---|---|
| Feature requirement | `PR-001` | Berurutan, tidak dipakai ulang. Fitur yang dihapus saat revisi ditandai *Deleted*. |
| Business rule | `BR-001` | Satu aturan per BR. Kolom "Terkait" berisi PR-ID. |
| Edge case | Nomor urut | Berisi skenario + perlakuan / `[TBD]` |
| UR | Dari URS | Tidak diubah; dipakai di kolom "Menjawab UR" dan Coverage |

## Feature Requirements

Pola: "**<User/aktor> dapat / mendapat <kemampuan> [sesuai BR-xxx]**." Fokus pada perilaku yang terlihat user/bisnis, bukan implementasi.

| ✅ | ❌ |
|---|---|
| "User dapat menukar poin menjadi voucher toko online sesuai BR-006" | "Backend memanggil API voucher toko online" |
| Satu fitur = satu kemampuan utama | Satu baris berisi tiga fitur |

## Business Rules

- Harus menjawab: siapa (eligibility), berapa (nilai), batas, kapan (berlaku/kedaluwarsa), dan pembatalan/refund (bila relevan).
- Nilai yang belum diputuskan → `[TBD]`, **tidak pernah diisi skill**.

## Acceptance Criteria (feature-level)

Format **Given / When / Then**, minimal 1 per fitur Must. AC menguji perilaku bisnis, bukan detail UI. AC story-level yang lebih rinci ditulis di Jira.

```
Given <kondisi awal>, when <aksi/event>, then <hasil yang dapat diverifikasi>.
```

## Success Metrics

| Jenis | Aturan |
|---|---|
| Lagging | Diambil dari objective URS |
| Leading | Bergerak lebih cepat dan terkait langsung dengan fitur |
| Guardrail | Wajib bila ada biaya per user / risiko ke fitur lain |

## Coverage

Status: **Covered** (sebut PR-ID), **Deferred** (sebut alasan + fase), **Missing** (tidak boleh ada di dokumen final kecuali user memutuskan; kalau begitu, catat di Open Items).

## Gaya

Bahasa Indonesia ringkas dengan istilah Product dalam bahasa Inggris. Tabel untuk data yang bisa dibandingkan. Executive Summary 3–5 kalimat.
