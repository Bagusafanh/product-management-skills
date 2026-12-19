# Tickets — Program Reward Poin

| Field | Value |
|---|---|
| Document ID | APP-2026-001-TICKETS |
| Project ID | APP-2026-001 |
| Version | v0.1 |
| Status | Approved |
| Date | 14 Desember 2026 |
| Source PRD | APP-2026-001-PRD v0.2 |
| Source HANDBACK | APP-2026-001-PROTOTYPE-HANDBACK (11 Desember 2026) |
| Source Tracking Plan | APP-2026-001-TRACKING-PLAN v0.1 |
| Release scope | MVP |
| Platform | Web + App |
| Prepared via | skill ticket-breakdown-docs |

## Ringkasan

| Item | Jumlah |
|---|---|
| Epic | 1 |
| Story | 6 (PM 1 · Design 1 · Fitur 4 · lainnya 0) |
| Subtask | 24 (PM 4 · Design 3 · BE 4 · FE Web 4 · FE App 4 · QA 5) |
| PR Coverage | 4/4 Must/Should ter-cover · Deferred 1 |
| Open questions | 2 |

## Konvensi

- Definition of Done: kode di-review, lulus AC, event tracking terverifikasi di DebugView, lulus QA di Web m-site dan App.
- Label: reward-poin, role, mvp
- Estimasi, assignee, dan sprint diisi saat grooming / sprint planning.

## EPIC · EP-01 · Program Reward Poin

- **Priority:** High
- **Status:** To Do
- **Labels:** reward-poin mvp
- **Links:** APP-2026-001-PRD, APP-2026-001-URS

**Description:**
Member dapat melihat saldo poin dan menukarnya dengan voucher belanja langsung di aplikasi dan web m-site, untuk menaikkan repeat purchase 30 hari dari 18% menjadi 24%. Scope MVP: kartu saldo, katalog reward, tukar poin, dan Voucher Saya. Dokumen: URS v0.2, PRD v0.2, prototype v1.1.0, tracking plan v0.1.

### STORY · ST-01 · [PM] Discovery, dokumentasi & delivery

- **Role:** PM
- **Priority:** Medium
- **Status:** In Progress
- **Labels:** reward-poin pm

**Description:**
Aktivitas Product Manager sepanjang SDLC inisiatif ini.

#### SUBTASK · ST-01-PM1 · [PM] Susun URS dan PRD

- **Role:** PM
- **Status:** Done
- **Links:** APP-2026-001-URS, APP-2026-001-PRD

**Description:**
URS v0.2 dan PRD v0.2 disetujui stakeholder.

#### SUBTASK · ST-01-PM2 · [PM] Tracking plan GA4

- **Role:** PM
- **Status:** Done
- **Links:** APP-2026-001-TRACKING-PLAN

**Description:**
Tracking plan v0.1 berisi 6 event, spec dataLayer, dan konfigurasi GTM.

#### SUBTASK · ST-01-PM3 · [PM] Putuskan nilai batas harian (BR-002)

- **Role:** PM
- **Status:** To Do
- **Links:** BR-002

**Description:**
Tetapkan nilai final batas penukaran per hari bersama tim Promo; update PRD dan tiket ST-05.

#### SUBTASK · ST-01-PM4 · [PM] UAT sign-off dan go-live

- **Role:** PM
- **Status:** To Do
- **Links:** APP-2026-001-UAT

**Description:**
Jalankan UAT bersama user, kumpulkan sign-off, dan koordinasikan rilis bertahap.

### STORY · ST-02 · [Design] Design & prototype

- **Role:** Design
- **Priority:** Medium
- **Status:** In Progress
- **Labels:** reward-poin design

**Description:**
Aktivitas Design dari handover sampai dukungan implementasi.

#### SUBTASK · ST-02-DS1 · [Design] Prototype end-to-end

- **Role:** Design
- **Status:** Done
- **Links:** APP-2026-001-HANDOVER

**Description:**
Prototype v1.1.0 dengan 6 skenario demo berjalan.

#### SUBTASK · ST-02-DS2 · [Design] Handback ke PM

- **Role:** Design
- **Status:** Done
- **Links:** APP-2026-001-PROTOTYPE-HANDBACK

**Description:**
Handback berisi 13 interaksi ber-ELM-ID, 9 state, dan Change Log DF-01/DF-02.

#### SUBTASK · ST-02-DS3 · [Design] Design review saat implementasi

- **Role:** Design
- **Status:** To Do

**Description:**
Review hasil build Web dan App terhadap prototype sebelum QA.

### STORY · ST-03 · Lihat saldo poin dan katalog reward

- **Priority:** High
- **Status:** To Do
- **Labels:** reward-poin mvp
- **Platform:** Web, App
- **Links:** PR-001, PR-002, BR-004, BR-005, BR-006, SCR-01, SCR-02
- **Depends on:** Loyalty Engine API saldo, CMS Promo

**User Story:**
As a member, I want to see my point balance and the rewards I can redeem, so that I know what I can get from my points.

**Acceptance Criteria:**
- AC1. Given member sudah login, when membuka Home, then kartu poin menampilkan saldo terbaru dari Loyalty Engine.
- AC2. Given member membuka Katalog Reward, when data termuat, then setiap reward menampilkan nama dan harga poin dari CMS Promo.
- AC3. Given stok sebuah reward 0, when katalog tampil, then reward ditandai "Habis" dan tidak bisa dipilih.
- AC4. Given katalog tampil, when data termuat, then event view_item_list terkirim.

**Notes:**
Prototype SCR-01, SCR-02. Harga poin di prototype masih dummy (5.000*, 10.000*, 20.000*).

#### SUBTASK · ST-03-BE · [BE] API saldo dan katalog reward

- **Role:** Backend
- **Links:** BR-004, BR-005, BR-006, PRD §7.2

**Description:**
Endpoint saldo (proxy Loyalty Engine, real-time) dan daftar reward (CMS Promo) dengan harga poin dan stok.

**Checklist:**
- [ ] Saldo real-time tanpa cache lama
- [ ] Stok 0 dikirim sebagai status habis
- [ ] Error handling bila Loyalty Engine tidak merespons

#### SUBTASK · ST-03-FEW · [FE Web] Kartu poin dan katalog (m-site)

- **Role:** Frontend Web
- **Links:** SCR-01, SCR-02, ELM-01-01, ELM-02-02, EV-01, EV-02

**Description:**
Kartu poin di Home, halaman katalog, badge "Habis", dan push dataLayer view_item_list.

#### SUBTASK · ST-03-FEA · [FE App] Kartu poin dan katalog

- **Role:** Frontend App
- **Links:** SCR-01, SCR-02, ELM-01-01, ELM-02-02, EV-01, EV-02

**Description:**
Kartu poin di Home, layar katalog, badge "Habis", dan event Firebase view_item_list.

#### SUBTASK · ST-03-QA · [QA] Uji saldo dan katalog

- **Role:** QA
- **Links:** AC1–AC4, EV-02

**Description:**
Uji AC1–AC4 di Web m-site, Android, dan iOS; verifikasi event di DebugView.

### STORY · ST-04 · Tukar poin dengan voucher

- **Priority:** High
- **Status:** To Do
- **Labels:** reward-poin mvp
- **Platform:** Web, App
- **Links:** PR-003, BR-001, BR-003, BR-004, BR-005, SCR-03, SCR-05, DF-01
- **Depends on:** ST-03, Promo Engine API voucher

**User Story:**
As a member, I want to exchange my points for a shopping voucher, so that I get a discount on my next purchase.

**Acceptance Criteria:**
- AC1. Given saldo cukup, when member menekan "Tukar Poin", then bottom sheet konfirmasi terbuka dengan harga poin dan sisa saldo.
- AC2. Given saldo kurang dari harga reward, when Detail Reward tampil, then tombol nonaktif bertuliskan "Poin kurang <n>".
- AC3. Given member menekan "Tukar Sekarang", when voucher berhasil terbit, then poin dipotong, layar Voucher Berhasil tampil dengan masa berlaku 30 hari, dan event spend_virtual_currency terkirim sekali.
- AC4. Given stok habis saat konfirmasi, when penukaran diproses, then pesan habis tampil dan poin tidak berkurang.
- AC5. Given proses penukaran berjalan, when member menekan tombol lagi, then tidak ada penukaran ganda.

**Notes:**
Konfirmasi berupa bottom sheet di Detail Reward (DF-01). Poin dipotong setelah voucher terbit (BR-001).

#### SUBTASK · ST-04-BE · [BE] API penukaran poin

- **Role:** Backend
- **Links:** BR-001, BR-003, BR-005, PRD §7.2

**Description:**
Urutan: cek saldo & stok → terbitkan voucher di Promo Engine → potong poin di Loyalty Engine. Idempotency key per penukaran.

**Checklist:**
- [ ] Idempotency key mencegah voucher ganda
- [ ] Rollback bila potong poin gagal
- [ ] Error code: out_of_stock, insufficient_points

#### SUBTASK · ST-04-FEW · [FE Web] Detail reward dan bottom sheet tukar (m-site)

- **Role:** Frontend Web
- **Links:** SCR-03, SCR-05, ELM-03-02, ELM-03-03, ELM-03-04, EV-03, EV-04, EV-05

**Description:**
Detail reward, state poin kurang, bottom sheet konfirmasi, loading, layar sukses, dan push dataLayer.

#### SUBTASK · ST-04-FEA · [FE App] Detail reward dan bottom sheet tukar

- **Role:** Frontend App
- **Links:** SCR-03, SCR-05, ELM-03-02, ELM-03-03, ELM-03-04, EV-03, EV-04, EV-05

**Description:**
Sama dengan Web, memakai komponen bottom sheet native dan event Firebase.

#### SUBTASK · ST-04-QA · [QA] Uji alur tukar poin

- **Role:** QA
- **Links:** AC1–AC5, EV-03, EV-04, EV-05

**Description:**
Uji happy path, poin kurang, stok habis, double tap; verifikasi saldo di Loyalty Engine dan event terkirim sekali.

### STORY · ST-05 · Tangani batas harian dan kegagalan penukaran

- **Priority:** High
- **Status:** To Do
- **Labels:** reward-poin mvp
- **Platform:** Web, App
- **Links:** PR-003, BR-001, BR-002, SCR-03, ST-03-04, ST-03-05
- **Depends on:** ST-04, ST-01-PM3

**User Story:**
As a member, I want clear information when my redemption cannot be processed, so that I know my points are safe and what to do next.

**Acceptance Criteria:**
- AC1. Given member sudah mencapai batas harian, when menekan "Tukar Sekarang", then pesan batas harian tampil dan poin tidak berkurang.
- AC2. Given terjadi gangguan jaringan atau sistem, when penukaran diproses, then pesan gagal dan tombol "Coba Lagi" tampil, poin tidak berkurang.
- AC3. Given member menekan "Coba Lagi", when penukaran berhasil, then hanya satu voucher yang terbit.
- AC4. Given penukaran gagal, when pesan tampil, then event reward_redeem_failed terkirim dengan error_type yang sesuai.

**Notes:**
Nilai batas harian [TBD] (dummy 3* di prototype), menunggu ST-01-PM3.

#### SUBTASK · ST-05-BE · [BE] Batas harian dan penanganan gagal

- **Role:** Backend
- **Links:** BR-001, BR-002

**Description:**
Counter penukaran per member per hari (zona waktu WIB), error code daily_limit, dan timeout handling ke Promo Engine.

#### SUBTASK · ST-05-FEW · [FE Web] State batas harian dan gagal (m-site)

- **Role:** Frontend Web
- **Links:** ST-03-04, ST-03-05, ELM-03-05, ELM-03-06, EV-06

**Description:**
Pesan batas harian, pesan gagal, tombol "Coba Lagi" dan "Tutup", push reward_redeem_failed.

#### SUBTASK · ST-05-FEA · [FE App] State batas harian dan gagal

- **Role:** Frontend App
- **Links:** ST-03-04, ST-03-05, ELM-03-05, ELM-03-06, EV-06

**Description:**
Sama dengan Web, termasuk penanganan offline perangkat.

#### SUBTASK · ST-05-QA · [QA] Uji batas harian dan kegagalan

- **Role:** QA
- **Links:** AC1–AC4, EV-06

**Description:**
Uji batas harian, simulasi gangguan jaringan, retry, dan pergantian hari.

### STORY · ST-06 · Lihat Voucher Saya

- **Priority:** Medium
- **Status:** To Do
- **Labels:** reward-poin mvp
- **Platform:** Web, App
- **Links:** PR-004, BR-003, SCR-06
- **Depends on:** ST-04

**User Story:**
As a member, I want to see all vouchers I have redeemed, so that I can use them before they expire.

**Acceptance Criteria:**
- AC1. Given member punya voucher, when membuka Voucher Saya, then daftar tampil dengan status Aktif, Dipakai, atau Kedaluwarsa.
- AC2. Given member belum punya voucher, when membuka Voucher Saya, then empty state dan tombol "Lihat Katalog" tampil.
- AC3. Given voucher melewati 30 hari, when daftar tampil, then status voucher Kedaluwarsa.

#### SUBTASK · ST-06-BE · [BE] API daftar voucher member

- **Role:** Backend
- **Links:** BR-003, PRD §7.2

**Description:**
Daftar voucher dari Promo Engine dengan status dan tanggal kedaluwarsa.

#### SUBTASK · ST-06-FEW · [FE Web] Halaman Voucher Saya (m-site)

- **Role:** Frontend Web
- **Links:** SCR-06, ELM-06-01, EV-01

#### SUBTASK · ST-06-FEA · [FE App] Layar Voucher Saya

- **Role:** Frontend App
- **Links:** SCR-06, ELM-06-01, EV-01

#### SUBTASK · ST-06-QA · [QA] Uji Voucher Saya

- **Role:** QA
- **Links:** AC1–AC3

**Description:**
Uji daftar, tiga status, empty state, dan voucher kedaluwarsa.

#### SUBTASK · ST-06-QA2 · [QA] Regresi end-to-end dan tracking

- **Role:** QA
- **Links:** EV-01, EV-02, EV-03, EV-04, EV-05, EV-06

**Description:**
Regresi alur penuh dari Home sampai Voucher Saya, dan QA checklist tracking plan §10.

## PR Coverage

| PR-ID | Fitur | Priority | Story | Status |
|---|---|---|---|---|
| PR-001 | Kartu saldo poin | Must | ST-03 | Covered |
| PR-002 | Katalog reward | Must | ST-03 | Covered |
| PR-003 | Tukar poin | Must | ST-04, ST-05 | Covered |
| PR-004 | Riwayat & Voucher Saya | Should | ST-06 | Covered |
| PR-005 | Bagikan voucher | Could | — | Deferred (fase 2) |

## Open Questions

| # | Pertanyaan | Terkait | PIC |
|---|---|---|---|
| 1 | Nilai final batas harian penukaran | BR-002, ST-05 | PM |
| 2 | Keputusan pengingat voucher kedaluwarsa H-3 | DF-02 | PM |
