# Standard Activities — story PM dan Design

Daftar default. Tampilkan ke PM di Phase ① dan sesuaikan (hapus, tambah, ubah nama). Aktivitas yang dokumennya sudah ada diberi `Status: Done`.

## Story `[PM] Discovery, dokumentasi & delivery`

| ID | Subtask | Output / DoD | Status default |
|---|---|---|---|
| `-PM1` | Susun URS | URS disetujui Business Owner | Done bila URS ada |
| `-PM2` | Susun PRD | PRD disetujui (versi terakhir) | Done bila PRD ada |
| `-PM3` | Handover ke Design | HANDOVER.md + PROTOTYPE-PROMPT.md terkirim | Done bila HANDOVER ada |
| `-PM4` | Review prototype & handback | Design Findings diputuskan, PRD direvisi bila perlu | Done bila HANDBACK ada dan DF sudah diputuskan |
| `-PM5` | Susun tracking plan | Tracking plan GA4/GTM disetujui | Done bila tracking plan ada |
| `-PM6` | Breakdown tiket | Dokumen tiket ini di-review dan di-import | To Do |
| `-PM7` | Grooming / backlog refinement | Story disepakati, estimasi terisi, open questions terjawab | To Do |
| `-PM8` | Sprint planning | Story masuk sprint dengan scope disepakati | To Do |
| `-PM9` | Daily standup & monitoring | Blocker ditindaklanjuti selama sprint (aktivitas berulang) | To Do |
| `-PM10` | UAT & sign-off | UAT bersama Business Owner selesai, go/no-go sesuai PRD §15 | To Do |
| `-PM11` | Release communication | Release note / komunikasi ke stakeholder | To Do |

Catatan: meeting berulang (standup) cukup satu subtask per epic, bukan satu per hari.

## Story `[Design] Design & prototype`

| ID | Subtask | Output / DoD | Status default |
|---|---|---|---|
| `-DS1` | UI design | Desain final per layar sesuai design system | Done bila desain sudah final |
| `-DS2` | Prototype interaktif | Prototype end-to-end sesuai HANDOVER | Done bila HANDBACK ada |
| `-DS3` | Handback ke PM | PROTOTYPE-HANDBACK.md terkirim | Done bila HANDBACK ada |
| `-DS4` | Design support saat development | Menjawab pertanyaan Engineering, aset siap dipakai | To Do |
| `-DS5` | Design review hasil implementasi | Hasil build dicek terhadap desain sebelum UAT | To Do |

## Aturan

- Story PM dan Design **tidak** memakai format As a / I want / So that; cukup tujuan singkat dan daftar subtask.
- Role subtask: `PM` untuk story PM, `Design` untuk story Design.
- Jangan menambah aktivitas yang tidak disetujui PM.
