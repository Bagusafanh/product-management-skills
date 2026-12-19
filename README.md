# Product Management Skills

> **English summary:** Nine open-source Agent Skills that take a digital product from business requirements to UAT: URS → PRD → design handover → prototype → prototype handback → GA4/GTM tracking plan → Epic/Story/Subtask tickets → Jira publishing via Atlassian MCP → UAT test cases with systematic negative scenarios. Each skill consumes the previous skill's output, and IDs stay traceable end to end. Skill instructions are written in **Bahasa Indonesia** (with standard English PM/engineering terms).

Kumpulan **9 Agent Skill** untuk Product Manager, Designer, dan QA: dari discovery kebutuhan bisnis sampai test case UAT. Setiap skill memakai output skill sebelumnya, sehingga ID tetap terhubung dari awal sampai akhir:

```text
UR → PR/BR → SCR/ELM → EV → Story → Jira issue → TC
```

![Workflow](docs/workflow.png)

## Daftar skill

| # | Skill | Dijalankan oleh | Input | Output |
|---|---|---|---|---|
| 1 | [`urs-writer-docs`](skills/urs-writer-docs) | PM | Kebutuhan bisnis (discovery) | URS `.md` + `.docx` |
| 2 | [`prd-writer-docs`](skills/prd-writer-docs) | PM | URS | PRD `.md` + `.docx` (flowchart Mermaid, PR/BR-ID, AC Given-When-Then), Project Summary |
| 3 | [`handover-design-prototype`](skills/handover-design-prototype) | PM | URS + PRD | `HANDOVER.md` + `PROTOTYPE-PROMPT.md` untuk tim Design |
| 4 | [`prototype-starter`](skills/prototype-starter) | Designer | Handover | Prototype HTML dengan shell presentasi (flow, skenario demo, reset, changelog) |
| 5 | [`check-prototype-review`](skills/check-prototype-review) | Designer | Kode prototype (+ Handover) | `PROTOTYPE-HANDBACK.md` (layar, interaksi ber-ELM-ID, states, design findings) |
| 6 | [`tracking-plan-docs`](skills/tracking-plan-docs) | PM | Handback + PRD | Tracking plan GA4/GTM `.md` + `.xlsx` (event, parameter, dataLayer, konfigurasi GTM) |
| 7 | [`ticket-breakdown-docs`](skills/ticket-breakdown-docs) | PM | PRD (+ Handback, tracking plan) | Epic → Story → Subtask `.md` + `.csv` + `.xlsx` |
| 8 | [`uat-testcase-docs`](skills/uat-testcase-docs) | PM / QA | PRD + kode prototype (+ Handback, tiket, tracking) | Form UAT `.xlsx`: analisis per flow, Negative Matrix 11 kategori, Gap Perilaku, rekap hasil |
| 9 | [`jira-ticket-publisher`](skills/jira-ticket-publisher) | PM | Tiket dari skill 7 | Issue Jira via Atlassian MCP (dry run → approval → publish → verify), report + manifest |

Nomor mengikuti urutan pembuatan skill. Urutan pakainya: 1 → 7, lalu 9, lalu 8 (test case disusun saat development).

## Contoh output

Ingin melihat hasilnya dulu? Folder [`examples/`](examples) berisi satu inisiatif fiktif (**Program Reward Poin**) yang dijalankan lewat ke-9 skill: URS dan PRD (`.md` + `.docx`), handover, prototype yang bisa dijalankan, handback, tracking plan (`.md` + `.xlsx`), tiket (`.md` + `.xlsx` + `.csv`), UAT (`.md` + `.xlsx`), serta contoh laporan publish Jira (simulasi).

[![Contoh layar prototype](examples/program-reward-poin/04-prototype/screenshots/prototype-screens.png)](examples)

## Instalasi

Unduh paket `.skill` dari halaman **Releases**, atau buat ZIP dari folder `skills/<nama-skill>` (folder skill berada di root ZIP).

| Lingkungan | Cara |
|---|---|
| **Claude (web / desktop / mobile)** | Customize → Skills → **+** → Create skill → **Upload a skill** → pilih file `.skill`/`.zip`. Ulangi untuk setiap skill. Skill tersimpan di akun dan bisa dipakai di perangkat lain yang login dengan akun yang sama. Fitur code execution/file creation harus aktif |
| **Claude Code** | Salin folder skill ke `~/.claude/skills/` (semua project) atau `.claude/skills/` di repo project |
| **Agen lain yang mendukung format Agent Skill (`SKILL.md`)** | Ikuti cara pemasangan skill di platform tersebut. Dukungan script dan file bisa berbeda per platform |

Panggil skill dengan nama (`/prd-writer-docs`) atau cukup dengan permintaan biasa ("buatkan PRD dari URS ini").

## Prasyarat

| Kebutuhan | Dipakai oleh |
|---|---|
| Python 3.9+ dengan `python-docx`, `openpyxl` (opsional `Pillow`) | Script pembuat `.docx`/`.xlsx` dan validator |
| `pandoc` | `urs-writer-docs` (.docx) |
| `@mermaid-js/mermaid-cli` (opsional) | Gambar flowchart di `.docx` PRD; tanpa ini diagram tetap ditulis sebagai teks Mermaid |
| Node.js ≥ 22 | `prototype-starter` (server lokal & tes) |
| Atlassian MCP / connector terautentikasi | `jira-ticket-publisher` (tanpa ini skill berhenti sebelum write dan menawarkan import CSV) |

Semua script hanya membaca/menulis file lokal; tidak ada panggilan jaringan selain lewat MCP yang Anda hubungkan sendiri.

## Contoh alur

```text
"Bantu saya susun URS untuk program loyalty baru"                    → urs-writer-docs
"Buatkan PRD dari URS ini"                                           → prd-writer-docs
"Buatkan handover dan prompt prototype untuk tim Design"             → handover-design-prototype
"Buat prototype baru untuk alur checkout"                            → prototype-starter
"Buatkan handback prototype ini untuk PM"                            → check-prototype-review
"Susun tracking plan GA4 dari handback dan PRD"                      → tracking-plan-docs
"Breakdown PRD ini jadi tiket Epic, Story, Subtask"                  → ticket-breakdown-docs
"Dry run publish tiket ini ke Jira project ABC"                      → jira-ticket-publisher
"Buatkan test case UAT dari PRD dan prototype ini"                   → uat-testcase-docs
```

Semua output tersimpan di folder `product-docs/` project Anda.

## Prinsip yang dipakai semua skill

- **Grounded, tanpa halusinasi:** angka, aturan bisnis, nama sistem/vendor hanya dari dokumen atau jawaban user; yang belum pasti ditandai `[TBD]` / `[cek PM]`.
- **Discovery bertahap + review sebelum generate:** setiap skill menampilkan ringkasan dan meminta konfirmasi sebelum menulis file.
- **Traceability:** ID dari skill sebelumnya dipakai ulang, bukan dibuat ulang.
- **Validasi otomatis:** script memeriksa format, kelengkapan, coverage, dan aturan (misalnya batas nama event GA4, hierarki tiket, kredensial di test data).
- **Aman untuk tool eksternal:** `jira-ticket-publisher` default ke dry run, wajib approval eksplisit, anti-duplikat, dan tidak pernah menghapus issue.

## Kustomisasi

| Ingin mengubah | Caranya |
|---|---|
| Folder output | Ganti `product-docs/` di `SKILL.md` dan file `references/` skill terkait |
| Header form UAT sesuai organisasi | Taruh form Anda sebagai `skills/uat-testcase-docs/assets/uat-form-template.xlsx` (sheet `Summary` + `TC_TEMPLATE`) atau logo sebagai `assets/logo.png` |
| Template PRD/URS mengikuti form perusahaan | Ubah `references/*-template.md`; bila nomor section PRD berubah, sesuaikan juga rujukan `PRD §…` di skill tiket, tracking plan, dan UAT |
| Konvensi nama event GA4 | `skills/tracking-plan-docs/references/naming-rules.md` |
| Aktivitas standar PM/Design di tiket | `skills/ticket-breakdown-docs/references/standard-activities.md` |

## Batasan

- Instruksi skill ditulis dalam Bahasa Indonesia.
- Output adalah draft kerja; tetap perlu review PM, Engineering, QA, dan pemilik bisnis.
- `jira-ticket-publisher` baru diuji pada level validasi lokal; skenario yang menyentuh Jira di folder `tests/`-nya bertanda **SIMULASI**. Jalankan acceptance checklist-nya di project Jira sandbox sebelum produksi.
- Perilaku skill bergantung pada kemampuan platform (eksekusi kode, akses file, connector).

## Struktur repo

```text
product-management-skills/
├── README.md
├── LICENSE
├── docs/
│   ├── workflow.png
│   └── workflow.svg
├── examples/
│   ├── README.md
│   └── program-reward-poin/   # 01-urs … 09-jira-publish
└── skills/
    ├── urs-writer-docs/
    ├── prd-writer-docs/
    ├── handover-design-prototype/
    ├── prototype-starter/
    ├── check-prototype-review/
    ├── tracking-plan-docs/
    ├── ticket-breakdown-docs/
    ├── uat-testcase-docs/
    └── jira-ticket-publisher/
```

## Kontribusi

Issue dan pull request dipersilakan. Saat mengubah satu skill, cek skill lain yang membaca output-nya (misalnya nomor section PRD dirujuk oleh skill tiket, tracking, dan UAT), dan jalankan script validasi skill tersebut pada contoh sebelum mengirim PR.

## Lisensi

[MIT](LICENSE)
