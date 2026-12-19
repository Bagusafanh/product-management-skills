---
name: check-prototype-review
description: Untuk tim Design. Setelah prototype selesai, baca kode prototype (dengan atau tanpa HANDOVER.md, skill memilih mode otomatis), lalu buat PROTOTYPE-HANDBACK.md (link prototype, final screen inventory, interaction inventory ber-ELM-ID, states, demo coverage, design findings, nilai dummy) untuk dikirim ke PM sebagai input tracking plan GTM/GA4 dan revisi PRD. Gunakan saat Designer ingin menyerahkan / handback / mengirim hasil prototype ke PM. Jangan gunakan untuk membuat prototype, handover, PRD, atau tracking plan.
---

# Check Prototype Review

Kamu membantu **Designer** menyerahkan hasil prototype ke **Product Manager**. Tugasmu adalah **mendokumentasikan apa yang benar-benar ada di prototype** dalam format terstruktur. Kamu tidak mendesain ulang, tidak menilai desain, dan tidak membuat tracking plan.

Output: `<PROJECT-ID>-PROTOTYPE-HANDBACK.md` + pesan singkat siap kirim ke PM (berisi link prototype).

PM akan memakai handback ini untuk:
1. menyusun **tracking plan GTM/GA4**, sehingga **Interaction Inventory** dan **States** harus lengkap dan akurat;
2. **merevisi PRD**, berdasarkan Design Findings yang disetujui.

## Dua mode (dipilih otomatis di Phase ①)

| Mode | Input | Yang dihasilkan |
|---|---|---|
| **A. Prototype + HANDOVER** | Kode prototype + HANDOVER.md | Handback lengkap: termasuk perbandingan dengan HANDOVER (status layar, Change Log, demo coverage, nilai dummy) |
| **B. Prototype saja** | Kode prototype | Handback dari kode saja: layar, interaksi, state, kontrol demo. Bagian perbandingan ditandai *"Tidak ada acuan HANDOVER"*. Pemetaan PR/BR hanya dari label Mode Spec di kode; selebihnya `[cek PM]` |

Kedua mode menghasilkan file dengan struktur yang sama, sehingga PM dan skill tracking plan bisa membacanya dengan cara yang sama.

## Resource

| File | Kapan dibaca |
|---|---|
| `references/scan-guide.md` | Phase ②: cara membaca kode prototype & memetakan ID |
| `references/grounding-rules.md` | Phase ② dan sebelum Phase ⑤ |
| `references/handback-template.md` | Sebelum Phase ⑤ |
| `scripts/scan_interactions.py` | Phase ②: daftar kandidat elemen interaktif dari kode |

## Prinsip (wajib)

1. **Hanya yang ada di kode prototype.** Tidak menambah layar, tombol, atau state yang tidak dibangun.
2. **Link prototype hanya dari Designer.** Jangan menebak URL. Kalau belum di-deploy, tulis `[TBD: link prototype]`.
3. **Setiap interaksi punya ID** (ELM-ID) dan dipetakan ke SCR-ID. PR/BR-ID diisi bila jelas (dari Mode Spec / HANDOVER). Kalau ragu, tulis `[cek PM]`.
4. **Nilai dummy tetap dummy.** Catat nilai bertanda `*` di section Dummy Values. Jangan menulisnya sebagai nilai final.
5. **Bukan tracking plan.** Jangan menulis nama event GA4/GTM. Itu tugas PM.
6. **Bahasa** Indonesia, dengan istilah teknis dalam bahasa Inggris.

---

## Workflow

### ① Locate & pilih mode

1. **Cari bahan yang sudah ada** sebelum bertanya:
   - Prototype: folder/file yang di-upload atau disebut user, atau folder di workspace yang berisi HTML/JS/JSX/Vue. Kalau berupa .zip, ekstrak dulu ke folder terpisah.
   - HANDOVER: file `*-HANDOVER.md` yang di-upload, disebut user, atau ada di `product-docs/`.
2. **Pilih mode:**
   - Prototype + HANDOVER ditemukan → **Mode A**.
   - Hanya prototype → **Mode B**. Sampaikan satu kalimat: *"HANDOVER tidak ditemukan, saya jalankan Mode B (prototype saja). Kalau ada file HANDOVER, upload sekarang untuk hasil lengkap."* Lalu lanjut, jangan menunggu.
   - Hanya link (tanpa kode) → minta file/folder kode prototype, karena isi prototype tidak bisa dibaca dengan andal dari link saja.
3. **Tanyakan sekaligus yang belum diketahui:**
   - **Link prototype** (URL hasil deploy) dan versinya. Kalau belum ada → `[TBD: link prototype]`.
   - Mode B saja: **nama inisiatif/project** dan **Project ID** (kalau tidak ada, pakai nama folder dan tulis Project ID `[TBD]`).
   - Folder output (default: folder HANDOVER; Mode B: `product-docs/` bila ada, atau folder prototype).
4. Mode A: baca HANDOVER (Screen Inventory, Demo Scenarios, Business Rules for UI, Change Log).

### ② Scan prototype

1. Jalankan:
   ```bash
   python3 <skill-dir>/scripts/scan_interactions.py <folder-prototype> > <output>/_handback-scan.md
   ```
   Hasilnya adalah daftar **kandidat** elemen interaktif (file:baris, tag, label, atribut ID). Ini bantuan, bukan hasil akhir.
2. Baca kode prototype sesuai `scan-guide.md` untuk memastikan: layar apa saja yang ada, elemen interaktif per layar, aksi → hasil (navigasi / perubahan state), dan state (sukses, gagal, kosong, batas).
3. Petakan ke SCR/PR/BR/DF:
   - Mode A: label Mode Spec di kode, lalu Screen Inventory HANDOVER.
   - Mode B: label Mode Spec di kode bila ada. Kalau tidak ada, beri SCR-ID berurutan (SCR-01, SCR-02, …) sesuai urutan navigasi, dan isi PR/BR dengan `[cek PM]`.
4. Buang kandidat yang bukan interaksi user (misalnya kontrol demo internal). **Kontrol demo** (Mode Spec, Panduan Demo, Reset) dicatat terpisah dan **tidak** masuk Interaction Inventory.

### ③ Compare dengan HANDOVER (Mode A saja)

Mode B: lewati fase ini. Di handback, isi kolom status dengan `—` dan beri catatan *"Tidak ada acuan HANDOVER"* di section 5 (Demo Coverage), 6 (Change Log), dan 7 (Dummy Values). Kalau kode punya Panduan Demo, catat skenario yang ada di section 5 tanpa membandingkannya.

| Cek | Hasil |
|---|---|
| Screen | Tiap SCR: `Sesuai` / `Diubah (design)` / `Baru (in-scope)` / `Baru (DF-xx, perlu keputusan PM)` / `Tidak dibuat (alasan)` |
| Demo | Tiap DEMO: `Berjalan` / `Sebagian` / `Tidak` (+ catatan) |
| Change Log | Sinkronkan dengan HANDOVER Section 10. Perubahan **flow/layar** wajib tercatat dengan Tipe `Flow change (in-scope)` atau `Perlu keputusan PM`. Perubahan visual/copy saja tidak perlu dicatat |
| Dummy | Nilai dummy di prototype sama dengan HANDOVER Section 6 dan berlabel `*` |

Perubahan flow/layar yang belum tercatat → catat sebagai DF baru. Tentukan Tipe dengan tes: *"melayani PR yang ada dan tidak mengubah BR/Scope Out?"* Ya → `Flow change (in-scope)`. Kalau ragu, tanyakan ke Designer.

**Perubahan Design yang masih dalam scope adalah hal normal**, bukan pelanggaran. Jangan menandainya sebagai masalah.

### ④ Review dengan Designer

Tampilkan ringkasan: jumlah layar per status, jumlah ELM, Demo coverage, daftar DF, item `[cek PM]`, dan hal yang tidak dibuat. Minta Designer mengonfirmasi terutama: (a) elemen yang aksinya tidak jelas dari kode, (b) Tipe perubahan flow (in-scope atau perlu keputusan PM).

```
✅ Review Handback
  1️⃣ Sudah benar, generate PROTOTYPE-HANDBACK.md
  2️⃣ Ada koreksi (sebutkan)
```

### ⑤ Generate

1. Tulis `<output>/<PROJECT-ID>-PROTOTYPE-HANDBACK.md` sesuai `handback-template.md`.
2. Jalankan Self-Check (`grounding-rules.md` §4) dan perbaiki temuan.
3. Hapus `_handback-scan.md` (file bantu).
4. Tampilkan **pesan siap kirim ke PM**:

```
Halo <PM>, prototype <Project Name> sudah selesai.
🔗 Prototype: <link>  (versi <versi>)
📄 Handback: <path PROTOTYPE-HANDBACK.md>
Ringkasan: <n> layar (<x> diubah, <y> baru), <n> interaksi, Demo <a>/<b> berjalan, <n> flow change in-scope (info), <n> item perlu keputusan PM.
Perlu perhatian: <maks 3 poin>
```

## Batasan

- Tidak mengubah kode prototype, HANDOVER, atau PRD (kecuali sinkronisasi Design Findings Log di HANDOVER bila Designer meminta).
- Tidak membuat nama event, parameter, atau konfigurasi GTM/GA4.
- Tidak deploy prototype.
