# Tickets — Program Reward

> Contoh input untuk jira-ticket-publisher (format output `ticket-breakdown-docs`). Data fiktif.

| Field | Value |
|---|---|
| Document ID | APP-2026-001-TICKETS |
| Project ID | APP-2026-001 |
| Version | v0.2 |
| Status | Approved |
| Date | 15 Desember 2026 |
| Source PRD | APP-2026-001-PRD v0.2 |
| Release scope | MVP |
| Platform | Web + App |
| Prepared via | skill ticket-breakdown-docs |

## Ringkasan

| Item | Jumlah |
|---|---|
| Epic | 1 |
| Story | 4 (PM 1 · Design 1 · Fitur 2) |
| Subtask | 10 (PM 2 · Design 1 · BE 2 · FE Web 1 · FE App 2 · QA 2) |

## EPIC · EP-01 · Program Reward

- **Priority:** High
- **Status:** To Do
- **Labels:** program-reward mvp

**Description:**
Program reward untuk meningkatkan retensi.

### STORY · ST-01 · [PM] Discovery, dokumentasi & delivery

- **Role:** PM
- **Priority:** Medium

#### SUBTASK · ST-01-PM1 · [PM] Susun URS

- **Role:** PM
- **Status:** Done

#### SUBTASK · ST-01-PM2 · [PM] Susun PRD

- **Role:** PM
- **Status:** Done

### STORY · ST-02 · [Design] Design & prototype

- **Role:** Design

#### SUBTASK · ST-02-DS1 · [Design] UI design

- **Role:** Design
- **Status:** Done

### STORY · ST-03 · Lihat saldo dan katalog reward

- **Priority:** High
- **Platform:** Web, App
- **Links:** PR-001, PR-002, SCR-01, SCR-02

**User Story:**
As a member, I want melihat saldo poin dan katalog reward, so that saya tahu reward apa yang bisa ditukar.

**Acceptance Criteria:**
- AC1. Given member login, when membuka halaman reward, then saldo poin terbaru tampil.
- AC2. Given katalog kosong, when membuka halaman reward, then empty state tampil.

#### SUBTASK · ST-03-BE · [BE] Data saldo & katalog

- **Role:** Backend
- **Links:** BR-001

**Description:**
Menyediakan data saldo dan katalog untuk SCR-01, SCR-02.

**Checklist:**
- [ ] Saldo real-time
- [ ] Katalog aktif saja

#### SUBTASK · ST-03-FEW · [FE Web] Halaman reward

- **Role:** Frontend Web

#### SUBTASK · ST-03-FEA · [FE App] Halaman reward

- **Role:** Frontend App

#### SUBTASK · ST-03-QA · [QA] Uji halaman reward

- **Role:** QA

### STORY · ST-04 · Tukar poin menjadi voucher

- **Priority:** High
- **Platform:** App
- **Links:** PR-003, PR-004, BR-004
- **Depends on:** ST-03

**User Story:**
As a member, I want menukar poin menjadi voucher, so that saya mendapat manfaat dari poin saya.

**Acceptance Criteria:**
- AC1. Given saldo cukup, when member menukar reward, then poin berkurang sesuai BR-004 [TBD] dan voucher tampil di riwayat.
- AC2. Given saldo tidak cukup, when member menekan Tukar, then pesan saldo tidak cukup tampil.

#### SUBTASK · ST-04-BE · [BE] Proses penukaran poin

- **Role:** Backend

#### SUBTASK · ST-04-FEA · [FE App] Alur tukar poin

- **Role:** Frontend App

#### SUBTASK · ST-04-QA · [QA] Uji alur tukar poin

- **Role:** QA

## PR Coverage

| PR-ID | Fitur | Priority | Story | Status |
|---|---|---|---|---|
| PR-001 | Lihat saldo | Must | ST-03 | Covered |
| PR-002 | Katalog reward | Must | ST-03 | Covered |
| PR-003 | Tukar poin | Must | ST-04 | Covered |
| PR-004 | Riwayat penukaran | Should | ST-04 | Covered |
| PR-005 | Bagikan voucher | Could | — | Deferred (fase 2) |
