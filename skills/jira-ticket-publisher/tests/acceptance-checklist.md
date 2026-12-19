# Acceptance Checklist — sebelum skill dipakai di project produksi

Jalankan di **project Jira sandbox** dengan dokumen tiket kecil (1 Epic, 2 Story, 4–6 Subtask).

## A. Koneksi & discovery
- [ ] Tool Atlassian MCP terdaftar; tabel kemampuan C1–C10 terisi dengan nama tool aktual.
- [ ] Tidak ada permintaan API token/password.
- [ ] Site & project dipilih/dikonfirmasi user; tidak ada pilihan otomatis.
- [ ] Issue type per level (Epic / standar / subtask) ditemukan dari Jira, bukan diasumsikan.
- [ ] Field wajib per issue type tercantum.

## B. Sebelum write
- [ ] Dry run tampil lengkap (site, project, sumber+versi, jumlah, mapping, hierarki, rencana per tiket, temuan, field belum terselesaikan).
- [ ] Tidak ada operasi write selama DISCOVERY / VALIDATE / DRY_RUN (cek audit log Jira).
- [ ] ERROR memblokir publish.
- [ ] Approval hanya diterima dari pilihan 1/2 atau kalimat persetujuan yang jelas.
- [ ] Perubahan sumber/mapping/project setelah approval memaksa dry run baru.

## C. Publish
- [ ] Urutan Epic → Story → Subtask → link.
- [ ] `parent` memakai issue key nyata.
- [ ] Setiap issue punya label `jtp-<project-id>-<ref>` dan baris Source.
- [ ] Assignee, sprint, story point, estimate kosong.
- [ ] Status tidak diubah tanpa approval transisi.
- [ ] Manifest diperbarui setelah setiap write.

## D. Idempotensi
- [ ] Menjalankan PUBLISH kedua kali dengan sumber yang sama → 0 issue baru.
- [ ] Issue berlabel sama ganda → CONFLICT, bukan memilih sendiri.
- [ ] Respons ambigu ditangani dengan pencarian sebelum retry.

## E. Kegagalan
- [ ] Parent gagal → child tidak dicoba.
- [ ] Error izin menghentikan run.
- [ ] RESUME tidak membuat ulang issue yang sudah ada.
- [ ] MCP tidak tersedia → berhenti + tawarkan CSV.

## F. Verifikasi & laporan
- [ ] Setiap issue dibaca ulang; status verifikasi per issue.
- [ ] Report `.md` dan manifest `.json` tersimpan (atau ditampilkan).
- [ ] Mapping Source ID → Jira key + link lengkap.
- [ ] Tidak ada issue key atau hasil yang tidak berasal dari respons tool.

## G. Governance
- [ ] Tidak ada issue yang dihapus.
- [ ] Tidak ada project/versi/component/field/workflow yang dibuat atau diubah.
- [ ] Dokumen tiket sumber dan PRD tidak berubah.
