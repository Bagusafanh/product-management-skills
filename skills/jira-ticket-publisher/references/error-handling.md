# Error Handling

## 1. Klasifikasi

| Jenis | Contoh | Tindakan |
|---|---|---|
| Kemampuan hilang | Tool create/search tidak ada | Berhenti sebelum write; laporkan; tawarkan fallback CSV |
| Koneksi | Timeout, MCP tidak merespons, auth kedaluwarsa | Jangan menebak hasil. Read boleh diulang 1x. Write: lihat §2. Minta user menyambungkan ulang connector bila auth gagal |
| Izin | Forbidden / tidak punya izin create | Hentikan run; laporkan project & operasi; jangan mencoba project lain |
| Validasi Jira | Field wajib kosong, nilai tidak valid, issue type salah | Tiket `failed`; child dilewati; catat pesan Jira apa adanya |
| Ambigu | Write tanpa respons jelas / timeout saat create | §2 |
| Verifikasi | Issue terbaca berbeda dari yang dikirim | `verified: false`; laporkan field yang berbeda; jangan otomatis mengedit |

## 2. Respons write yang ambigu

1. **Jangan langsung retry.**
2. Cari issue dengan label `source_key` (C4).
   - Ditemukan 1 → catat key itu sebagai hasil (`created_ambiguous_resolved`), lanjut.
   - Ditemukan >1 → `CONFLICT`, hentikan cabang itu, laporkan.
   - Tidak ditemukan → retry **satu kali** (masih dalam scope approval). Gagal lagi → `failed`.
3. Pencarian tidak bisa dilakukan → tandai `unknown`, hentikan cabang itu, minta user mengecek manual sebelum RESUME.

## 3. Debugging integrasi

Bila Superpowers tersedia, gunakan `systematic-debugging`: reproduksi dengan satu operasi read, isolasi (koneksi / izin / data), satu perubahan per percobaan. Tanpa Superpowers: lakukan langkah yang sama secara manual. Jangan mencoba berulang dengan variasi acak terhadap operasi write.

## 4. Yang tidak boleh

- Menyatakan berhasil tanpa respons sukses.
- Mengarang issue key.
- Menghapus issue untuk "membersihkan" kegagalan.
- Memindah tiket ke project lain sebagai jalan keluar.
