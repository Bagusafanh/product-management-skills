# Jira Publish Report — <Project Name>

| Field | Value |
|---|---|
| Document ID | <PROJECT-ID>-JIRA-PUBLISH-REPORT |
| Version | v<versi> |
| Project ID | <PROJECT-ID> |
| Sumber | <file> · <versi> · checksum <...> |
| Jira site | <url> |
| Jira project | <KEY> |
| Mode | <PUBLISH / RESUME / VERIFY> |
| Run | <run_id> · mulai <waktu> · selesai <waktu> |
| Plan hash | <hash> |
| Approval | <waktu> · pilihan <1/2> · "<kutipan singkat>" |
| Manifest | <PROJECT-ID>-JIRA-PUBLISH-MANIFEST.json |
| Prepared via | skill jira-ticket-publisher |

## 1. Ringkasan

| Total | Created | Existing | Skipped | Failed | Conflict | Verified |
|---|---|---|---|---|---|---|
| <n> | <n> | <n> | <n> | <n> | <n> | <n> |

Status run: <completed / partial / stopped>

## 2. Source ID → Jira issue

| Ref | Tipe | Parent | Summary | Hasil | Jira key | Link | Verifikasi |
|---|---|---|---|---|---|---|---|
| EP-01 | Epic | — | <...> | created | <KEY-1> | <url> | verified |

*Issue key hanya dari respons tool Jira; baris tanpa key berarti issue tidak dibuat.*

## 3. Link & transisi

| Operasi | Tiket | Hasil |
|---|---|---|
| <...> | <...> | <...> |

## 4. Error

| Ref | Operasi | Pesan (dari Jira/MCP) | Dampak |
|---|---|---|---|
| <...> | <...> | <...> | <child dilewati: ...> |

## 5. Warning

| Kode | Tiket | Pesan |
|---|---|---|
| <...> | <...> | <...> |

## 6. Langkah pemulihan

1. <misalnya: lengkapi field wajib X di mapping → jalankan RESUME>
2. <misalnya: cek manual issue dengan label jtp-... untuk konflik>

## 7. Catatan

- Tidak ada issue yang dihapus, ditimpa, atau ditransisikan tanpa approval.
- Assignee, sprint, story point, estimate tidak diisi.
