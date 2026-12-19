# Diagram Guide (Mermaid)

Diagram ditulis sebagai blok ```mermaid di file .md. `build_docx.py` merendernya menjadi gambar di .docx (butuh `mmdc`).

## Kapan dibuat

| Diagram | Kondisi | Section PRD |
|---|---|---|
| **User Journey Flow** (`flowchart TD`) | Selalu | 7.1 |
| **Cross-system Flow** (`sequenceDiagram`) | Ada integrasi lintas produk/sistem | 7.2 |
| **State Diagram** (`flowchart LR` dengan node status) | Ada siklus status (streak, order, approval) | 9.1 |

## Aturan isi (grounding)

- Hanya langkah dan keputusan yang dikonfirmasi user.
- Node keputusan menyebut BR-ID/PR-ID, misalnya `{Memenuhi syarat?<br/>BR-008}`.
- Aturan belum ada → cabang berlabel `[TBD]`.
- Tampilkan draft diagram saat Review; generate hanya versi yang dikonfirmasi.

## Aturan tampilan (agar gambar terbaca)

- Maksimal **±10 node** per `flowchart TD`. Lebih dari itu → pecah menjadi beberapa diagram berurutan (misalnya 7.1a *Onboarding & aktivitas*, 7.1b *Reward & penukaran*), supaya teks tetap terbaca di Word.
- Kalau `build_docx.py` memberi WARNING "terlalu tinggi", wajib pecah diagram lalu render ulang.
- Label node maksimal ±6 kata; gunakan `<br/>` untuk baris kedua.
- Label edge 1–3 kata (`Ya`, `Tidak`, `Gagal`).
- Untuk state diagram, gunakan `flowchart LR` (bukan `stateDiagram-v2`), karena label transisi `stateDiagram-v2` mudah bertumpuk.
- Hindari karakter `"` `(` `)` di label tanpa kutip; bila perlu, bungkus label dengan `"..."`.
- Tanpa styling/warna kustom.

## Contoh

```mermaid
flowchart TD
    A([User buka aplikasi]) --> B{Sudah consent?<br/>BR-009}
    B -- Belum --> C[Minta consent<br/>PR-006]
    B -- Sudah --> D[Lakukan aktivitas<br/>PR-005]
    C --> D
    D --> E{Syarat minimal?<br/>BR-008}
    E -- Tidak --> D
    E -- Ya --> F[Poin + streak<br/>PR-001, PR-002]
```

```mermaid
flowchart LR
    S0((Mulai)) --> A[Streak aktif]
    A -- ada aktivitas --> A
    A -- hari terlewat --> F{Freeze ada?<br/>BR-002}
    F -- Ya --> A
    F -- Tidak --> R[Streak reset]
    R -- aktivitas --> A
```

```mermaid
sequenceDiagram
    actor U as User
    participant H as App
    participant K as Store
    U->>H: Tukar poin (PR-003)
    H->>K: Minta voucher [mekanisme: Refinement #2]
    K-->>H: Voucher
    H-->>U: Voucher tersedia
```

## Cek hasil

Setelah render, buka PNG di `product-docs/_working/diagrams/` bila memungkinkan. Kalau label bertumpuk atau gambar terlalu tinggi, perpendek label atau pecah diagram, lalu render ulang.
