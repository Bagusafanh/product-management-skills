# Scan Guide — membaca kode prototype

Prototype bisa berupa HTML statis, atau framework (React/Vue/Svelte) di atas template kerangka tim Design. Gunakan `scan_interactions.py` sebagai titik awal, lalu baca kodenya.

## 1. Menemukan layar

Cari pola berikut:
- route / view / page (router config, `switch(screen)`, `showScreen('...')`, komponen per folder `screens/`/`pages/`);
- section yang ditampilkan bergantian (`data-screen`, `id="scr-..."`, class `screen`);
- tab konteks (App / Web / CMS) dari template kerangka.

Bila prototype punya **Mode Spec**, label SCR-ID biasanya ada di atribut (`data-scr`, `data-spec`) atau di objek konfigurasi. Itu sumber pemetaan paling andal.

## 2. Menemukan elemen interaktif

| Jenis | Pola di kode |
|---|---|
| Tombol / CTA | `<button>`, `role="button"`, `onClick`, `@click`, `on:click`, `addEventListener('click'` |
| Link / navigasi | `<a href>`, `navigate(`, `router.push(`, `showScreen(` |
| Input / form | `<input>`, `<select>`, `<textarea>`, `<form>`, `onSubmit`, `onChange` |
| Toggle / pilihan | checkbox, switch, radio, tab, segmented control |
| Gesture | swipe, long-press, drag (cari handler `touch`/`pointer`) |
| Modal / sheet | elemen yang membuka dialog, bottom sheet, toast |

Untuk setiap elemen catat: layar, jenis, **label yang tampil** (teks persis), aksi → hasil (layar tujuan / state berubah / data berubah), dan kondisi (misalnya hanya tampil bila saldo cukup).

## 3. Menemukan state

Cari kondisi yang mengubah tampilan: `if/else`, ternary, `v-if`, `{cond && ...}`, class `is-error`/`empty`/`disabled`, pesan error/sukses, toast. Catat pemicu dan tampilannya secara ringkas.

## 4. Penomoran ID

| ID | Format | Contoh |
|---|---|---|
| Layar | Pakai SCR-ID dari HANDOVER. Layar baru → SCR berikutnya; tambahkan DF-ID dari Change Log | `SCR-09 (DF-02)` |
| Elemen | `ELM-<nomor SCR>-<urut>` | `ELM-05-01` |
| State | `ST-<nomor SCR>-<urut>` | `ST-05-02` |

Urutkan ELM per layar dari atas ke bawah sesuai tampilan.

## 5. Yang tidak dicatat di Interaction Inventory

- Kontrol demo: Mode Spec, Panduan Demo, Reset Demo, switcher konteks presentasi. Catat di section "Kontrol Demo" saja.
- Elemen dekoratif tanpa aksi.
- Elemen yang ada di kode tetapi tidak pernah tampil (dead code). Sebutkan di "Not built / known gaps" bila relevan.
