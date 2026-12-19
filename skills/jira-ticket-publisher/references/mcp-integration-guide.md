# MCP Integration Guide — Atlassian MCP

## 1. Prinsip

- Pakai koneksi **Atlassian MCP yang sudah terautentikasi** di lingkungan user. Jangan meminta API token/password; jangan memasang middleware (n8n, Make, Zapier) atau MCP server self-hosted.
- **Nama tool berbeda antar lingkungan dan versi.** Selalu daftar tool yang tersedia (tool list / tool search dari platform), baca deskripsi & parameter-nya, lalu petakan ke kemampuan di §2.
- Jangan memanggil REST API Jira langsung (curl/HTTP) sebagai pengganti MCP.
- Setiap klaim harus berasal dari respons tool. Tool error / timeout / respons kosong = **tidak terverifikasi**.

## 2. Peta kemampuan

| Kode | Kemampuan | Wajib untuk | Contoh nama tool yang pernah ditemui (bukan jaminan) |
|---|---|---|---|
| C1 | Daftar site/resource Atlassian yang bisa diakses | Semua mode | `getAccessibleAtlassianResources` |
| C2 | Daftar/baca project Jira | Semua mode | `getVisibleJiraProjects` |
| C3 | Metadata issue type & field per project (field wajib, allowed values) | VALIDATE ke atas | `getJiraProjectIssueTypesMetadata`, `getJiraIssueTypeMetaWithFields` |
| C4 | Cari issue (JQL atau setara) | DRY_RUN ke atas (duplikat) | `searchJiraIssuesUsingJql` |
| C5 | Buat issue (termasuk field parent) | PUBLISH, RESUME | `createJiraIssue` |
| C6 | Baca issue by key | VERIFY, PUBLISH (verifikasi) | `getJiraIssue` |
| C7 | Buat issue link | Opsional (dependensi) | bervariasi; sering tidak tersedia |
| C8 | Daftar & jalankan transisi | Opsional (status) | `getTransitionsForJiraIssue`, `transitionJiraIssue` |
| C9 | Edit issue | Hanya update yang disetujui terpisah | `editJiraIssue` |
| C10 | Info user saat ini / izin | Disarankan | `atlassianUserInfo` |

Aturan:
- **C1, C2, C3, C4, C5, C6** wajib untuk PUBLISH. Salah satu hilang → PUBLISH tidak boleh jalan.
- C4 hilang → duplikat tidak bisa dicek → tiket yang belum ada di manifest **tidak boleh dibuat**.
- C7 hilang → dependensi ditulis di Description + WARNING di report (tidak gagal).
- C8 hilang → transisi tidak dilakukan + WARNING.
- C10 hilang → izin diketahui dari hasil operasi; laporkan sebagai INFO.

## 3. Urutan discovery (Phase 02)

1. Daftar tool → isi tabel kemampuan (tersedia/tidak + nama tool aktual).
2. C1 → daftar site. Lebih dari satu → minta user memilih (tampilkan nama + URL).
3. C2 → daftar project pada site terpilih. Cocokkan dengan target dari user; jangan menebak.
4. C10 bila ada → akun yang dipakai (tampilkan nama/email yang dikembalikan tool saja).
5. Izin: tidak ada cara pasti sebelum write → catat "izin create akan dibuktikan pada operasi pertama" sebagai INFO; bila metadata C3 tidak mengembalikan issue type untuk create, perlakukan sebagai indikasi izin kurang (ERROR).

## 4. Format konten

- Jira Cloud menyimpan Description dalam format dokumen kaya (ADF). Banyak tool MCP menerima markdown/teks dan mengonversinya. Baca skema parameter tool: kirim format yang diterima; bila tidak jelas, kirim teks markdown sederhana (heading, bullet, bernomor).
- Field `parent` diisi **issue key Jira** (misalnya `ABC-12`), bukan ID sumber.
- Label tanpa spasi.

## 5. Platform

| Platform | Catatan |
|---|---|
| Claude | Atlassian connector/MCP harus terhubung dan diizinkan di percakapan. Skill hanya aktif bila terpasang di akun/proyek yang mendukung skill |
| ChatGPT | Membutuhkan connector/MCP Atlassian yang mendukung aksi tulis di workspace; kemampuan bisa hanya-baca |
| OpenAI Codex | Membutuhkan server MCP Atlassian dikonfigurasi di klien; shell tersedia sehingga script opsional bisa dipakai |

Instalasi skill di satu platform tidak otomatis membuatnya tersedia di platform, workspace, atau perangkat lain.
