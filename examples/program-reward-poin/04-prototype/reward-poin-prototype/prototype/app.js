// Prototype Program Reward Poin (aplikasi fiktif TokoContoh). Semua data adalah dummy; tidak ada data yang dikirim.
const app = document.querySelector('#app');
const params = new URLSearchParams(location.search);
const FLOWS = {
  'tukar-poin': ['new', 'insufficient', 'out-of-stock', 'limit', 'error'],
  'voucher-saya': ['returning', 'empty'],
};
const DAILY_LIMIT = 3; // BR-002 [TBD], dummy 3*
const CATALOG = [
  { id: 'v10', name: 'Voucher Belanja Rp10.000', points: 5000, stock: 120 },
  { id: 'v25', name: 'Voucher Belanja Rp25.000', points: 10000, stock: 40 },
  { id: 'v50', name: 'Voucher Belanja Rp50.000', points: 20000, stock: 15 },
  { id: 'ongkir', name: 'Voucher Ongkir Rp15.000', points: 6000, stock: 0 },
];
const INITIAL_STOCK = CATALOG.map((r) => r.stock);

let flow = FLOWS[params.get('flow')] ? params.get('flow') : 'tukar-poin';
let scenario = FLOWS[flow].includes(params.get('scenario')) ? params.get('scenario') : FLOWS[flow][0];
let state, timer, spec = false;

const fmt = (n) => n.toLocaleString('id-ID');
const tag = (text) => `<span class="spec">${text}</span>`;

function freshState() {
  const vouchers = scenario === 'returning' ? [
    { code: 'RWD-2K9P1*', name: 'Voucher Belanja Rp10.000', status: 'Aktif', until: '9 Jan 2027' },
    { code: 'RWD-7Q4M2*', name: 'Voucher Belanja Rp25.000', status: 'Dipakai', until: '2 Jan 2027' },
    { code: 'RWD-1H8Z5*', name: 'Voucher Belanja Rp10.000', status: 'Kedaluwarsa', until: '30 Nov 2026' },
  ] : [];
  return {
    balance: scenario === 'insufficient' ? 3000 : 12500,
    redeemedToday: scenario === 'limit' ? DAILY_LIMIT : 0,
    vouchers,
    failNext: scenario === 'error',
    stockOutOnConfirm: scenario === 'out-of-stock',
    selected: null,
    busy: false,
  };
}

function frame(title, body, back) {
  app.className = spec ? 'spec-on' : '';
  app.innerHTML = `
    <header class="topbar">
      ${back ? '<button class="back" data-action="back" aria-label="Kembali">←</button>' : ''}
      <h1>${title}</h1>
      <button class="spec-toggle" data-action="spec" aria-pressed="${spec}">Mode Spec</button>
    </header>
    ${body}`;
  app.querySelector('[data-action="spec"]').onclick = () => { spec = !spec; app.classList.toggle('spec-on', spec); app.querySelector('[data-action="spec"]').setAttribute('aria-pressed', String(spec)); };
  if (back) app.querySelector('[data-action="back"]').onclick = back;
}

function home() {
  frame('TokoContoh', `
    <section class="section">
      ${tag('SCR-01 · PR-001 · BR-006')}
      <p class="hello">Hai, Member Contoh</p>
      <div class="points">
        <small>Poin kamu</small>
        <strong id="balance">${fmt(state.balance)}*</strong>
        <button class="btn light" data-action="open-catalog">Tukar Poin</button>
      </div>
      <button class="link" data-action="open-vouchers">Voucher Saya →</button>
      <p class="dummy">*contoh, saldo real-time dari Loyalty Engine (BR-006)</p>
    </section>`);
  app.querySelector('[data-action="open-catalog"]').onclick = catalog;
  app.querySelector('[data-action="open-vouchers"]').onclick = () => vouchers(home);
}

function catalog() {
  const items = CATALOG.map((r) => `
    <li><button class="item" data-reward="${r.id}" ${r.stock === 0 ? 'disabled aria-disabled="true"' : ''}>
      <div><b>${r.name}</b><span>${fmt(r.points)}* poin</span></div>
      ${r.stock === 0 ? '<span class="badge off">Habis</span>' : '<span class="badge">Tersedia</span>'}
    </button></li>`).join('');
  frame('Katalog Reward', `
    <section class="section">
      ${tag('SCR-02 · PR-002 · BR-004 · BR-005')}
      <p class="meta">Poin kamu: <b>${fmt(state.balance)}*</b></p>
      <ul class="list">${items}</ul>
      <p class="dummy">*contoh harga poin; diatur Tim Loyalty di CMS Promo (BR-004)</p>
    </section>`, home);
  app.querySelectorAll('[data-reward]').forEach((b) => {
    b.onclick = () => { state.selected = CATALOG.find((r) => r.id === b.dataset.reward); detail(); };
  });
}

function detail() {
  const r = state.selected;
  const short = r.points - state.balance;
  frame('Detail Reward', `
    <section class="section">
      ${tag('SCR-03 · PR-003 · BR-003 · BR-004')}
      <div class="hero">${r.name.replace('Voucher ', '')}</div>
      <h2 style="font-size:18px;margin:0 0 6px">${r.name}</h2>
      <p class="meta">${fmt(r.points)}* poin · Berlaku 30 hari setelah ditukar · Bisa dipakai untuk semua produk.</p>
      ${short > 0
        ? `<button class="btn" disabled data-action="redeem">Poin kurang ${fmt(short)}</button>
           <p class="note">Kumpulkan poin dari belanja untuk menukar reward ini.</p>`
        : '<button class="btn" data-action="redeem">Tukar Poin</button>'}
    </section>`, catalog);
  const btn = app.querySelector('[data-action="redeem"]');
  if (short <= 0) btn.onclick = () => confirmSheet();
}

function confirmSheet(message) {
  const r = state.selected;
  const sheet = document.createElement('div');
  sheet.className = 'sheet-backdrop';
  sheet.innerHTML = `
    <div class="sheet" role="dialog" aria-modal="true" aria-labelledby="sheet-title">
      ${tag('SCR-03 bottom sheet · DF-01 · BR-001 · BR-002')}
      <h2 id="sheet-title">Tukar ${fmt(r.points)}* poin?</h2>
      <div class="row"><span>Poin kamu</span><b>${fmt(state.balance)}*</b></div>
      <div class="row"><span>Sisa setelah tukar</span><b>${fmt(state.balance - r.points)}*</b></div>
      ${message || ''}
      <div data-slot="progress"></div>
      <div class="actions">
        <button class="btn ghost" data-action="cancel">Batal</button>
        <button class="btn" data-action="confirm">Tukar Sekarang</button>
      </div>
    </div>`;
  app.querySelector('.sheet-backdrop')?.remove();
  app.append(sheet);
  sheet.querySelector('[data-action="cancel"]').onclick = () => sheet.remove();
  sheet.querySelector('[data-action="confirm"]').onclick = () => redeem(sheet);
}

function redeem(sheet) {
  if (state.busy) return; // cegah tukar ganda (double tap)
  state.busy = true;
  sheet.querySelectorAll('button').forEach((b) => { b.disabled = true; });
  sheet.querySelector('[data-slot="progress"]').innerHTML = '<div class="loading" role="status" aria-label="Memproses"></div>';
  timer = setTimeout(() => {
    state.busy = false;
    if (state.redeemedToday >= DAILY_LIMIT) {
      return result(sheet, `Kamu sudah menukar ${DAILY_LIMIT}* kali hari ini. Coba lagi besok. <br><small>*contoh, final [TBD] BR-002</small>`, 'Tutup', () => sheet.remove());
    }
    if (state.stockOutOnConfirm) {
      state.selected.stock = 0;
      return result(sheet, 'Reward sudah habis. Poin kamu tidak berkurang.', 'Pilih reward lain', catalog);
    }
    if (state.failNext) {
      state.failNext = false; // simulasi: percobaan berikutnya berhasil
      confirmSheet('<div class="alert">Gagal menukar poin. Periksa koneksi lalu coba lagi. Poin kamu tidak berkurang.</div>');
      relabel('Coba Lagi');
      return;
    }
    state.balance -= state.selected.points; // BR-001: poin dipotong setelah voucher terbit
    state.redeemedToday += 1;
    const voucher = { code: 'RWD-9F3K7*', name: state.selected.name, status: 'Aktif', until: '16 Jan 2027' };
    state.vouchers.unshift(voucher);
    success(voucher);
  }, 700);
}

function relabel(text) {
  const b = app.querySelector('[data-action="confirm"]');
  if (b) b.textContent = text;
}

function result(sheet, text, label, next) {
  sheet.querySelector('.sheet').innerHTML = `
    ${tag('SCR-03 bottom sheet · state gagal')}
    <h2>Penukaran belum berhasil</h2>
    <div class="alert">${text}</div>
    <button class="btn" data-action="result">${label}</button>`;
  sheet.querySelector('[data-action="result"]').onclick = next;
}

function success(v) {
  frame('Voucher Berhasil', `
    <section class="section">
      ${tag('SCR-05 · PR-003 · BR-003')}
      <div class="voucher">
        <span class="badge">Aktif</span>
        <code>${v.code}</code>
        <b>${v.name}</b>
        <p class="meta">Berlaku sampai ${v.until} (30 hari)</p>
      </div>
      <p class="meta">Sisa poin kamu: <b>${fmt(state.balance)}*</b></p>
      <button class="btn" data-action="open-vouchers">Lihat Voucher Saya</button>
      <button class="link" data-action="home">Kembali ke Home</button>
    </section>`);
  app.querySelector('[data-action="open-vouchers"]').onclick = () => vouchers(home);
  app.querySelector('[data-action="home"]').onclick = home;
}

function vouchers(back) {
  const badge = (s) => s === 'Aktif' ? 'badge' : s === 'Kedaluwarsa' ? 'badge err' : 'badge off';
  const body = state.vouchers.length
    ? `<ul class="list">${state.vouchers.map((v) => `
        <li class="item"><div><b>${v.name}</b><span>${v.code} · berlaku s.d. ${v.until}</span></div><span class="${badge(v.status)}">${v.status}</span></li>`).join('')}</ul>`
    : `<div class="empty"><p>Belum ada voucher.<br>Tukar poinmu jadi voucher belanja.</p>
        <button class="btn" data-action="open-catalog">Lihat Katalog</button></div>`;
  frame('Voucher Saya', `<section class="section">${tag('SCR-06 · PR-004 · BR-003')}${body}</section>`, back);
  app.querySelector('[data-action="open-catalog"]')?.addEventListener('click', catalog);
}

function reset() {
  clearTimeout(timer);
  CATALOG.forEach((r, i) => { r.stock = INITIAL_STOCK[i]; });
  state = freshState();
  if (flow === 'voucher-saya') return vouchers(home);
  home();
}

window.addEventListener('message', (event) => {
  if (event.source !== window.parent || event.origin !== location.origin || event.data?.type !== 'prototype:reset') return;
  if (!FLOWS[event.data.flow]?.includes(event.data.scenario)) return;
  flow = event.data.flow; scenario = event.data.scenario; reset();
});
reset();
if (window.parent !== window) window.parent.postMessage({ type: 'prototype:ready' }, location.origin);
