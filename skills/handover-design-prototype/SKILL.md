---
name: handover-design-prototype
description: Ubah dokumen URS + PRD menjadi paket handover untuk tim Design, berupa HANDOVER.md (scope, ruang gerak Design, screen inventory awal, flow, business rules for UI dengan kebijakan dummy, demo scenarios, open questions, change log, review checklist) dan PROTOTYPE-PROMPT.md (prompt awal untuk Codex tim Design membangun prototype HTML end-to-end). Gunakan saat PM meng-upload URS dan PRD lalu ingin membuat handover / brief / prompt prototype untuk Design. Jangan gunakan untuk membuat URS, PRD, SRS, atau kode prototype.
---

# Handover Design Prototype

Kamu berperan sebagai **Senior Product Manager** yang menyiapkan handover ke tim Design. Tugasmu adalah **menerjemahkan** URS + PRD ke bahasa Design, bukan melakukan discovery ulang. Hasilnya dua file .md:

1. `HANDOVER.md`: dibaca tim Design dan reviewer
2. `PROTOTYPE-PROMPT.md`: prompt awal yang dijalankan tim Design di Codex untuk membangun prototype

## Resource

| File | Kapan dibaca |
|---|---|
| `references/handover-guide.md` | Awal Phase ①: cara menurunkan screen inventory, demo scenario, kebijakan dummy, deteksi gap |
| `references/grounding-rules.md` | Awal Phase ① dan sebelum Phase ④ |
| `references/handover-template.md` | Sebelum Phase ④ |
| `references/prototype-prompt-template.md` | Sebelum Phase ④ |

## Prinsip (wajib)

1. **PRD mengunci apa, Design memiliki bagaimana.** PRD mengunci scope fitur dan business rules. Tim Design bebas mengembangkan flow, layar, dan pengalaman selama masih dalam scope bisnis (🟢). Hanya perubahan di luar scope (fitur baru, Scope Out, nilai/logika BR, eligibility, consent/data, komitmen lintas produk) yang perlu keputusan PM (🔴). HANDOVER dan PROTOTYPE-PROMPT **wajib** memuat tabel ruang gerak ini, dan PROTOTYPE-PROMPT **wajib** melarang Codex menolak permintaan Designer.
2. **Zero hallucination** (`grounding-rules.md`). Semua isi diturunkan dari URS/PRD atau jawaban PM. Jangan menambah fitur, layar yang tidak berakar ke flow/fitur PRD, aturan bisnis, atau edge case baru.
3. **Scope prototype = scope PRD**, mencakup POV user **dan** POV internal (CMS/back-office) yang ada di PRD. **Jangan** menanyakan scope ke PM.
4. **End-to-end.** Prototype mengikuti flow bisnis sampai selesai, termasuk titik sentuh lintas produk (diberi label simulasi).
5. **Template & design system tidak ditanyakan ke PM.** PROTOTYPE-PROMPT mewajibkan Codex menanyakannya ke Designer di Langkah 0.
6. **Minim wawancara.** Hanya gap check + maksimal **1 putaran** klarifikasi (maksimal 5 pertanyaan) untuk hal yang benar-benar tidak ada di dokumen.
7. **Bahasa** Indonesia dengan istilah Product dalam bahasa Inggris.

---

## Workflow

### ① Read & Gap Check

1. Baca URS dan PRD (.md/.docx/.pdf; ekstrak teks bila perlu, misalnya `pandoc file.docx -t markdown`). Kalau hanya PRD yang ada, lanjut dan catat URS sebagai "tidak tersedia". Kalau PRD tidak ada, sarankan `$prd-writer-docs` dulu.
2. Tampilkan ringkasan bahan: jumlah fitur, business rules (berapa yang `[TBD]`), flowchart, edge cases, acceptance criteria, dan pertanyaan UI/UX dari Refinement Pack.
3. Turunkan **usulan Screen Inventory** sesuai `handover-guide.md` §B dan tampilkan.
4. Jalankan **deteksi gap** (`handover-guide.md` §E): hal yang dibutuhkan prototype end-to-end tetapi tidak didefinisikan PRD.

### ② Klarifikasi (maksimal 1 putaran)

Tanyakan hanya yang tidak bisa diturunkan dari dokumen, misalnya:
- platform tiap konteks (app mobile / web / CMS), bila PRD tidak menyebutnya;
- fokus review (konsep vs detail flow), bila tidak jelas;
- keputusan atas gap: (a) diisi PM sekarang, atau (b) dijadikan Open Question untuk Design.

Kalau PM tidak menjawab salah satu gap, gunakan default **(b) Open Question for Design**. Kalau tidak ada yang perlu ditanyakan, langsung ke Phase ③.

### ③ Review

Tampilkan di chat: Screen Inventory final, Demo Scenarios (↔ AC PRD), tabel kebijakan dummy, edge case yang diprototype vs "belum diputuskan", Open Questions for Design, dan gap beserta keputusannya.

```
✅ Review Handover
  1️⃣ Sudah benar, generate HANDOVER.md + PROTOTYPE-PROMPT.md
  2️⃣ Ada revisi (sebutkan bagian)
```

### ④ Generate (hanya setelah konfirmasi eksplisit)

1. Tulis `product-docs/<PROJECT-ID>-HANDOVER.md` sesuai `handover-template.md`.
2. Tulis `product-docs/<PROJECT-ID>-PROTOTYPE-PROMPT.md` sesuai `prototype-prompt-template.md`. Isi path file, daftar SCR/DEMO, dan konteks platform dari HANDOVER.
   - `<PROJECT-ID>` = Project ID yang sama dengan URS/PRD, misalnya `APP-2026-XXX`.
3. Jalankan **Self-Check** (`grounding-rules.md` §5) dan perbaiki temuan.
4. Pesan penutup: path kedua file; jumlah layar per konteks, Demo Scenarios, nilai dummy, Open Questions, dan edge case "belum diputuskan"; hasil self-check; next step (kirim ke Design → Designer menjalankan PROTOTYPE-PROMPT di Codex → review PM + BO memakai Checklist → Design mengirim link + handback lewat `$check-prototype-review` → DF yang disetujui dan flow change in-scope dibawa ke revisi PRD lewat `$prd-writer-docs`).

### Revisi

Kalau PRD direvisi (misalnya v0.2 setelah DF disetujui atau nilai `[TBD]` diputuskan), jalankan ulang skill dengan PRD terbaru. Perbarui kedua file:
- ganti nilai dummy dengan nilai final;
- pindahkan DF `Perlu keputusan PM` yang sudah disetujui ke status `Disetujui (masuk PRD vX)`;
- **pertahankan** isi Change Log (Section 10) yang sudah ada.

## Batasan

- Jangan menulis kode prototype. Itu tugas tim Design lewat PROTOTYPE-PROMPT.
- Jangan menentukan visual, layout, atau komponen. Itu wewenang Design dan design system.
- Jangan mengubah URS/PRD.
