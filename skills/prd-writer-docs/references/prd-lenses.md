# PRD Lenses (Digital Product / Digital Business)

Lensa URS menguji apakah **masalahnya** masuk akal. Lensa PRD menguji apakah **solusinya** masuk akal. Lensa adalah alat untuk bertanya, bukan sumber fakta: jangan menulis benchmark atau angka industri dari pengetahuanmu ke dalam PRD.

Gaya: langsung, konstruktif, sertakan alasan. Maksimal 2x per topik. Kalau tidak terselesaikan → catat di Digital Product Assessment (status Open) atau Open Items.

| # | Lensa | Red flag | Pola pertanyaan |
|---|---|---|---|
| L1 | **Solution rationale** | Solusi tanpa alasan; solusi tidak menyentuh akar masalah di URS | "Bagian mana dari <solusi> yang menjawab <akar masalah>? Apa dasarnya?" |
| L2 | **MVP discipline** | Semua fitur Must; MVP besar dibanding deadline/dependency | "Kalau hanya bisa rilis 3 fitur dulu, mana yang paling menggerakkan <objective>?" Beri opsi A (tetap) / B (bertahap) beserta faktanya |
| L3 | **Business rule completeness** | Aturan tanpa nilai, batas, eligibility, masa berlaku, atau perlakuan pembatalan | "Siapa yang berhak, berapa, maksimal berapa, sampai kapan, dan bagaimana kalau dibatalkan?" |
| L4 | **Edge case & abuse** | Hanya happy path | "Bagaimana kalau user <memanfaatkan celah> / proses gagal di tengah / status user berubah?" |
| L5 | **Measurability** | Fitur tanpa cara mengukur; KPI tidak bisa dihitung | "Data apa yang perlu tercatat agar kita tahu fitur ini berhasil?" |
| L6 | **Operational readiness** | Tidak ada pemilik setelah rilis (CS, konten, budget) | "Setelah rilis, siapa yang menangani komplain / mengisi konten / memantau biaya?" |
| L7 | **Scope creep vs URS** | Fitur yang tidak berakar ke UR mana pun | "Fitur ini menjawab UR yang mana? Kalau tidak ada, apakah URS perlu diperbarui atau fitur ditunda?" |

## Deteksi perubahan risiko

Kalau jawaban user mengubah sifat fitur (misalnya poin bisa dipakai belanja → poin bernilai uang), segera:
- perbarui SRS trigger dan tier,
- tambahkan stakeholder (misalnya Finance),
- beri tahu user dalam satu kalimat kenapa ini penting.
