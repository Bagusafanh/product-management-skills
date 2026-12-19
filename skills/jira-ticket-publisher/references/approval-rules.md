# Approval Rules (Phase 08)

## 1. Pilihan yang ditampilkan

```
✅ Approval Publish Jira — <PROJECT-ID> → <SITE> / <PROJECT KEY>
Plan hash: <hash>
  1️⃣ Approve dan publish semua tiket yang lolos validasi
  2️⃣ Approve dan publish tiket terpilih (sebutkan Ticket Ref)
  3️⃣ Revisi mapping field
  4️⃣ Selesaikan error validasi dulu
  5️⃣ Batalkan publish
```

Jawaban yang berlaku sebagai approval: memilih **1** atau **2** (dengan daftar Ref) secara eksplisit, atau kalimat yang jelas menyetujui plan ini ("ya, publish sesuai preview"). Diam, "oke" tanpa konteks yang jelas, pertanyaan, atau jawaban untuk hal lain **bukan** approval → tanyakan ulang.

## 2. Scope approval = plan hash

Approval hanya berlaku untuk kombinasi:
- file sumber + versi + checksum isi tiket;
- site + project key;
- mapping field (termasuk strategi role, issue type per level);
- daftar tiket dalam scope + status rencana (`CREATE`/`EXISTS`/...);
- operasi yang diusulkan (create, link, transisi yang disetujui, update yang disetujui terpisah).

Bila shell tersedia, `normalize_tickets.py --plan` menghitung hash dari unsur di atas. Tanpa shell: tulis ringkasan scope secara eksplisit di approval template; itu yang menjadi acuan.

## 3. Pembatalan approval

Approval **gugur** dan dry run baru wajib dibuat bila:
- isi sumber/versi berubah, atau sumber dipilih ulang;
- project/site berubah;
- mapping berubah;
- daftar tiket bertambah/berubah, atau status rencana berubah (misalnya `EXISTS` baru ditemukan);
- operasi baru ditambahkan (transisi, link, update).

Mengurangi scope (mengeluarkan tiket beserta child-nya) dari plan yang sudah disetujui boleh tanpa approval baru, asalkan dicatat.

## 4. Persetujuan terpisah

Butuh approval **tersendiri**, tidak ikut pilihan 1/2:
- update/overwrite issue existing;
- transisi status (termasuk ke Done);
- assignee, sprint, story point, estimate.

## 5. Catatan audit

Catat di manifest: waktu, pilihan user (kutip singkat), plan hash, daftar Ref yang disetujui.
