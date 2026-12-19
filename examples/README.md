# Contoh Output

> **English:** A complete, fictional end-to-end example. One initiative ("Program Reward Poin" for a fictional shop app *TokoContoh*) is run through all 9 skills, so you can open every output — Markdown, Word, Excel, CSV, a runnable prototype, and a simulated Jira publish report — before installing anything.

Folder ini berisi satu inisiatif fiktif, **Program Reward Poin** untuk aplikasi belanja fiktif *TokoContoh* (Project ID `APP-2026-001`). Inisiatif ini dijalankan lewat ke-9 skill secara berurutan. Setiap output dibuat dengan script bawaan skill dan lolos validasinya, jadi Anda bisa melihat hasil akhirnya sebelum memasang skill.

Semua nama, angka, dan sistem di contoh ini **fiktif**. Nilai yang bertanda `*` adalah nilai dummy, seperti aturan yang berlaku di skill.

![Layar prototype](program-reward-poin/04-prototype/screenshots/prototype-screens.png)

## Isi per langkah

| # | Skill | Folder | File | Yang bisa dilihat |
|---|---|---|---|---|
| 1 | `urs-writer-docs` | [01-urs](program-reward-poin/01-urs) | `URS_v0.2.md`, **`.docx`** | Kebutuhan bisnis UR-001…006, stakeholder, success metric |
| 2 | `prd-writer-docs` | [02-prd](program-reward-poin/02-prd) | `PRD_v0.2.md`, **`.docx`**, `PROJECT-SUMMARY.md` | Feature requirement PR-xxx, business rule BR-xxx, 4 flowchart Mermaid, AC Given-When-Then, coverage URS → PRD |
| 3 | `handover-design-prototype` | [03-handover](program-reward-poin/03-handover) | `HANDOVER.md`, `PROTOTYPE-PROMPT.md` | Screen inventory awal, demo scenario DEMO-01…06, change log Design |
| 4 | `prototype-starter` | [04-prototype](program-reward-poin/04-prototype) | Proyek prototype + screenshot | Prototype HTML yang bisa dijalankan, dengan sidebar flow/skenario, reset, dan Mode Spec |
| 5 | `check-prototype-review` | [05-handback](program-reward-poin/05-handback) | `PROTOTYPE-HANDBACK.md` | 13 interaksi ber-ELM-ID, 9 state, demo coverage, DF-01/DF-02 |
| 6 | `tracking-plan-docs` | [06-tracking-plan](program-reward-poin/06-tracking-plan) | `TRACKING-PLAN_v0.1.md`, **`.xlsx`** | 6 event GA4, parameter, spec dataLayer, tag/trigger/variable GTM, QA checklist |
| 7 | `ticket-breakdown-docs` | [07-tickets](program-reward-poin/07-tickets) | `TICKETS_v0.1.md`, **`.xlsx`**, **`.csv`** | 1 Epic, 6 Story, 24 Subtask (PM, Design, BE, FE Web, FE App, QA); CSV siap import |
| 8 | `uat-testcase-docs` | [08-uat](program-reward-poin/08-uat) | `UAT_v0.1.md`, **`.xlsx`** | 18 test case (5 positive, 13 negative), Flow Analysis, Negative Matrix 11 kategori, Gap Perilaku |
| 9 | `jira-ticket-publisher` | [09-jira-publish](program-reward-poin/09-jira-publish) | `JIRA-DRY-RUN`, `JIRA-PUBLISH-REPORT`, `MANIFEST.json` | **SIMULASI**: format dry run, laporan publish, dan manifest untuk resume |

Urutan pemakaian di proyek nyata: 1 → 7, lalu 9, lalu 8 (test case disusun saat development).

## Jejak ID dari awal sampai akhir

Satu contoh untuk mengikuti ID antar dokumen, yaitu penukaran yang gagal karena stok habis:

| Dokumen | ID |
|---|---|
| URS | UR-003 Menukar poin menjadi voucher belanja |
| PRD | PR-003 Tukar poin · BR-005 Stok habis · Edge case #2 |
| Handover | DEMO-03 |
| Handback | ELM-03-04 "Tukar Sekarang" · ST-03-03 state stok habis |
| Tracking plan | EV-06 `reward_redeem_failed` (`error_type = out_of_stock`) |
| Tiket | ST-04 AC4 · ST-04-BE / FEW / FEA / QA |
| Jira (simulasi) | CONTOH-16 (Story ST-04) |
| UAT | TC-RWD-007 (Negative · STATE) |

## Menjalankan prototype

Butuh Node.js 22 atau lebih baru.

```bash
cd examples/program-reward-poin/04-prototype/reward-poin-prototype
npm run dev      # buka alamat yang muncul di terminal
npm test         # tes bawaan starter
```

Di sidebar pilih flow **Tukar Poin** atau **Voucher Saya**, lalu pilih skenario (berhasil, poin kurang, stok habis, batas harian, gagal jaringan, voucher kosong). Tombol **Mode Spec** menampilkan label SCR/PR/BR di setiap layar.

## Catatan

- **Jira (langkah 9) adalah simulasi.** Contoh ini tidak terhubung ke Jira. Site `example.atlassian.net`, project `CONTOH`, dan key `CONTOH-n` fiktif. Saat skill dipakai sungguhan, issue key hanya diambil dari respons Jira.
- **Bahasa:** isi dokumen memakai Bahasa Indonesia, sama seperti instruksi skill.
- File `.docx` dan `.xlsx` bisa dibuat ulang dari `.md` dengan script di folder `scripts/` setiap skill, misalnya:

```bash
python3 skills/tracking-plan-docs/scripts/build_xlsx.py examples/program-reward-poin/06-tracking-plan/APP-2026-001-TRACKING-PLAN_v0.1.md
```
