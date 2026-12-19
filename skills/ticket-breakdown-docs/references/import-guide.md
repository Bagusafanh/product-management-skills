# Import Guide — CSV tiket

`build_tickets.py` menghasilkan dua urutan:

| File | Urutan | Untuk |
|---|---|---|
| `.xlsx` sheet **Tickets** | **Story → subtask-nya → Story berikutnya → subtask-nya** (Epic di paling atas; subtask menjorok, story tebal & berwarna) | Dibaca saat review dan grooming |
| `.csv` | Semua Epic, lalu semua Story, lalu semua Sub-task | Import ke Jira (paling aman: parent selalu sudah ada sebelum child) |

`Issue ID` dinomori sesuai urutan di sheet (1, 2, 3, …), jadi nomornya sama di kedua file. Kalau tool Anda menerima urutan Story → subtask di CSV, jalankan dengan `--csv-tree`.

## Kolom CSV

| Kolom | Isi |
|---|---|
| `Issue ID` | Nomor urut angka (1, 2, 3, …) unik di file ini, dipakai untuk relasi parent |
| `Parent` | `Issue ID` (angka) milik parent; kosong untuk Epic |
| `Ticket Ref` | ID di dokumen (`EP-01`, `ST-03`, `ST-03-BE`) untuk ketertelusuran |
| `Parent Ref` | `Ticket Ref` milik parent |
| `Issue Type` | `Epic` / `Story` / `Sub-task` |
| `Summary` | Judul tiket |
| `Description` | Deskripsi lengkap (user story, catatan, checklist), teks markdown |
| `Acceptance Criteria` | AC (story fitur) |
| `Role` | PM / Design / Backend / Frontend Web / Frontend App / QA |
| `Priority` | High / Medium / Low |
| `Labels` | Dipisah spasi |
| `Status` | To Do / Done |
| `Links` | PR / BR / SCR / ELM / EV yang dirujuk |
| `Depends On` | Ticket Ref yang menjadi dependensi |

## Jira Cloud

1. Pastikan fitur **Sub-tasks** aktif di pengaturan Jira (System → Work items/Issues → Sub-tasks). Kalau tidak aktif, field parent untuk subtask tidak muncul saat mapping.
2. Pakai **External system import → CSV** (butuh akses admin) atau import CSV di level project sesuai hak akses Anda.
3. Mapping kolom:
   - `Issue ID` → **Issue ID**
   - `Parent` → **Parent** (berisi Issue ID angka milik parent, bukan issue key seperti `PROJ-1`)
   - `Issue Type` → **Issue Type** (sesuaikan nama tipe bila di Jira Anda berbeda, misalnya `Subtask`)
   - `Summary`, `Description`, `Priority`, `Labels` → field dengan nama sama
   - `Acceptance Criteria` → custom field AC bila ada; bila tidak, gabungkan ke Description sebelum import (jalankan script dengan `--merge-ac`)
   - `Role` → Component atau custom field; atau abaikan dan pakai `Labels`
   - `Ticket Ref`, `Links`, `Depends On` → custom field teks, atau abaikan
4. Jangan mengubah urutan baris: Epic di atas, lalu Story, lalu Sub-task.
5. Field **Epic Link** sudah digantikan **Parent** di Jira Cloud; tidak perlu kolom Epic Link.
6. Jira Data Center/Server: hierarki bisa memakai `Epic Link` (Story → Epic, dengan `Epic Name` di baris Epic) dan `Parent Id` (Sub-task → Story). Sesuaikan kolom bila perlu.

Uji dulu dengan beberapa baris sebelum mengimpor seluruh file.

## Tool lain

Hampir semua tool (Linear, ClickUp, Asana, Azure DevOps, Trello via power-up, GitHub Projects) menerima CSV. Langkah umum:
1. Import CSV dan petakan `Summary`, `Description`, `Issue Type`, `Priority`, `Labels`.
2. Relasi parent biasanya dipetakan lewat kolom ID/Parent; bila tool hanya mendukung 2 level, jadikan Epic sebagai project/milestone dan import Story + Sub-task.
3. Bila tool tidak mendukung sub-task lewat CSV, gunakan `Parent Ref` untuk menghubungkan secara manual atau lewat API tool tersebut.

## Opsi script

| Opsi | Fungsi |
|---|---|
| `--prd <file>` | Cek coverage PR terhadap PRD |
| `--merge-ac` | Gabungkan Acceptance Criteria ke Description di CSV |
| `--csv-tree` | CSV memakai urutan Story → subtask (sama seperti sheet) |
| `--check-only` | Validasi saja, tanpa membuat file |
