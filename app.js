"use strict";
// ───────── Susunan tes ─────────
const SUB = [
  { id: "verbal", nm: "Verbal", g: ["kosakata", "padanan", "analogi", "pemahaman"] },
  { id: "kuantitatif", nm: "Kuantitatif", g: ["hitung", "deret", "komparasi", "cerita"] },
  { id: "penalaran", nm: "Penalaran", g: ["formal", "analitis", "ruang", "logis"] },
];
const KEL = {
  kosakata: ["Kosakata", 25], padanan: ["Padanan/Lawan Kata", 25], analogi: ["Analogi Verbal", 25], pemahaman: ["Pemahaman", 15],
  hitung: ["Hitung Menghitung", 25], deret: ["Deretan Bilangan", 25], komparasi: ["Komparasi Kuantitatif", 25], cerita: ["Soal Cerita", 15],
  formal: ["Logika Formal", 15], analitis: ["Penalaran Analitis", 15], ruang: ["Penalaran Keruangan", 15], logis: ["Penalaran Logis", 25],
};
const GI = Object.keys(KEL), MENIT = 60, HURUF = "ABCDE";
const subDari = g => SUB.find(s => s.g.includes(g));
const jumlah = s => s.g.reduce((a, g) => a + KEL[g][1], 0);

// ───────── Penyimpanan ─────────
// log: [waktu, mode(0 paket,1 latihan), kelompok, paket, nomor, jawaban(-1 kosong), benar, detik]
const KUNCI = "tpa.v1", kosong = () => ({ v: 1, log: [], hasil: [], aktif: null, putaran: {} });
let D = kosong();
try { const x = JSON.parse(localStorage.getItem(KUNCI)); if (sahih(x)) D = x; } catch {}
function sahih(x) {
  const bil = (a, b, c) => Number.isInteger(a) && a >= b && a < c;
  return !!x && x.v === 1 && Array.isArray(x.log) && Array.isArray(x.hasil) && !!x.putaran && typeof x.putaran === "object" &&
    x.log.every(e => Array.isArray(e) && e.length === 8 && e.every(Number.isFinite) && bil(e[2], 0, 12) && bil(e[3], 0, 10) && bil(e[4], 0, KEL[GI[e[2]]][1])) &&
    x.hasil.every(h => h && Number.isFinite(h.t) && bil(h.s, 0, 3) && bil(h.p, 0, 10) && Array.isArray(h.j) && h.j.length === jumlah(SUB[h.s]) && Number.isFinite(h.b) && Number.isFinite(h.d) && Array.isArray(h.k)) &&
    (!x.aktif || (bil(x.aktif.s, 0, 3) && bil(x.aktif.p, 0, 10) && Array.isArray(x.aktif.j) && x.aktif.j.length === jumlah(SUB[x.aktif.s]) && Array.isArray(x.aktif.r) && Array.isArray(x.aktif.w) && Number.isFinite(x.aktif.akhir) && bil(x.aktif.i, 0, x.aktif.j.length)));
}
function simpan() {
  try { localStorage.setItem(KUNCI, JSON.stringify(D)); }
  catch { if (!simpan.gagal) { simpan.gagal = 1; alert("Progres tidak dapat disimpan di browser ini. Ekspor progresmu dari Dashboard sebelum menutup halaman."); } }
}
const bank = {};
async function muat(g) {
  if (!bank[g]) { const r = await fetch(`data/${g}.json`); if (!r.ok) throw Error(r.status); bank[g] = await r.json(); }
  return bank[g];
}
const soalPaket = async (s, p) => (await Promise.all(SUB[s].g.map(muat))).flatMap((b, i) => b[p].map((q, n) => ({ q, g: SUB[s].g[i], p, n })));

// ───────── Bantuan ─────────
const $ = (s, e = document) => e.querySelector(s), app = $("#app"), dlg = $("#dlg");
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const persen = (b, t) => t ? Math.round(b / t * 100) + "%" : "–";
const tgl = t => new Date(t).toLocaleDateString("id-ID", { day: "numeric", month: "short", year: "numeric" });
const lama = d => { d = Math.max(0, Math.round(d)); return `${String(Math.floor(d / 60)).padStart(2, "0")}:${String(d % 60).padStart(2, "0")}`; };
const meter = (b, t) => `<span class="meter" aria-hidden="true"><i style="width:${t ? b / t * 100 : 0}%"></i></span>`;
const I = {
  tutup: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  kisi: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/><circle cx="12" cy="12" r="2.5"/></svg>',
};
const tema = () => `<button class="ikon tema" type="button" role="switch" aria-checked="${document.documentElement.dataset.tema === "gelap"}" aria-label="Mode gelap" title="Ganti mode terang/gelap"><svg class="surya" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/></svg><svg class="bulan" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/></svg></button>`;
const NAV = [["#/", "Dashboard", '<path class="isi" d="M4 20V11h4v9zM10 20V4h4v16zM16 20v-6h4v6z"/>'], ["#/paket", "Paket Soal", '<path d="M6 3h12v18H6z"/><circle class="isi" cx="9.5" cy="9" r="1.2"/><circle class="isi" cx="9.5" cy="15" r="1.2"/><path d="M13 9h2.5M13 15h2.5"/>'], ["#/latihan", "Per Kelompok", '<circle cx="12" cy="12" r="9"/><circle class="isi" cx="12" cy="12" r="4"/>']];
const nav = k => `<nav class="nav" aria-label="Menu utama">${NAV.map(([h, t, i]) => `<a href="${h}"${h === k ? ' aria-current="page"' : ""}><svg viewBox="0 0 24 24" aria-hidden="true">${i}</svg>${t}</a>`).join("")}</nav>`;
const halaman = (k, isi) => { app.innerHTML = nav(k) + `<main class="hal">${isi}${tema()}</main>`; };
function dialog(isi) { dlg.innerHTML = `<div class="dlg">${isi}</div>`; if (!dlg.open) dlg.showModal(); }
dlg.addEventListener("click", e => { if (e.target === dlg || e.target.closest("[data-tutup]")) dlg.close(); });
const tanya = (judul, teks, ya, fn, bahaya) => {
  dialog(`<h2>${judul}</h2><p>${teks}</p><div class="baris"><button class="tbl ${bahaya ? "bahaya" : "utama"}" id="ya">${ya}</button><button class="tbl" data-tutup>Batal</button></div>`);
  $("#ya").onclick = () => { dlg.close(); fn(); };
};

// ───────── Statistik ─────────
let saring = "semua";
// Performa memakai jawaban terbaru saja, sebanyak dua set tiap kelompok (50 atau 30), supaya kemajuan cepat terlihat.
// lalu = jendela sebelumnya (pembanding tren), semua = sepanjang waktu.
function statistik(mode) {
  const nol = () => ({ b: 0, t: 0, d: 0, dt: 0 }), s = Object.fromEntries(GI.map(g => [g, { ...nol(), lalu: nol(), semua: nol() }]));
  const tambah = (x, b, j, d) => { x.t++; x.b += b; if (j >= 0) { x.d += d; x.dt++; } };
  for (let i = D.log.length - 1; i >= 0; i--) {
    const [, m, k, , , j, b, d] = D.log[i], g = GI[k], x = s[g], N = KEL[g][1] * 2;
    if (mode === "paket" && m || mode === "latihan" && !m) continue;
    if (x.semua.t < N) tambah(x, b, j, d); else if (x.semua.t < 2 * N) tambah(x.lalu, b, j, d);
    tambah(x.semua, b, j, d);
  }
  return s;
}
function tren(x, lalu) {
  if (lalu.t < 10) return "";
  const p = Math.round(x.b / x.t * 100) - Math.round(lalu.b / lalu.t * 100);
  return p ? ` <span class="tren ${p > 0 ? "naik" : "turun"}"><span aria-hidden="true">${p > 0 ? "▲" : "▼"} ${Math.abs(p)}</span><span class="sr">${p > 0 ? "naik" : "turun"} ${Math.abs(p)} poin</span></span>` : "";
}
const gabung = xs => xs.reduce((a, x) => ({ b: a.b + x.b, t: a.t + x.t, d: a.d + x.d, dt: a.dt + x.dt }), { b: 0, t: 0, d: 0, dt: 0 });
const terakhir = () => { const m = new Map(); for (const e of D.log) m.set(`${e[2]}.${e[3]}.${e[4]}`, e); return m; };

function dashboard() {
  const st = statistik(saring), ada = D.log.length, a = D.aktif;
  const lemah = GI.filter(g => st[g].t >= 10).sort((x, y) => st[x].b / st[x].t - st[y].b / st[y].t)[0];
  halaman("#/", `
  <header class="kepala"><h1>Dashboard</h1><p class="redup">${ada ? `${new Set(D.log.map(e => e[2] + "." + e[3] + "." + e[4])).size.toLocaleString("id-ID")} dari 2.500 soal sudah kamu temui.` : "Belum ada jawaban. Kerjakan satu paket atau latihan, lalu performamu muncul di sini."}</p></header>
  ${a ? pitaLanjut(a) : !ada ? `<div class="baris"><a class="tbl utama" href="#/paket">Mulai paket soal</a><a class="tbl" href="#/latihan">Latihan per kelompok</a></div>` : ""}
  <section class="kisi" style="grid-template-columns:none">
    <div class="baris antara"><h2>Performa</h2><div class="saring" role="group" aria-label="Sumber data">${[["semua", "Semua"], ["paket", "Paket"], ["latihan", "Latihan"]].map(([k, t]) => `<button data-s="${k}" aria-pressed="${k === saring}">${t}</button>`).join("")}</div></div>
    <div class="kisi">${SUB.map(s => { const x = gabung(s.g.map(g => st[g])), sm = gabung(s.g.map(g => st[g].semua)), lalu = s.g.every(g => st[g].lalu.t >= 10) ? gabung(s.g.map(g => st[g].lalu)) : { t: 0 }; return `<section class="lembar"><div class="sub-atas"><h3>${s.nm}</h3><div class="baris antara"><span class="besar angka">${persen(x.b, x.t)}${tren(x, lalu)}</span><span class="redup kecil angka" style="text-align:right">${x.t ? `${x.b} benar dari ${x.t}<br>${x.dt ? Math.round(x.d / x.dt) + " detik/soal" : "&nbsp;"}` : "belum ada data"}</span></div>${meter(x.b, x.t)}${sm.t > x.t ? `<span class="redup kecil angka">Sepanjang waktu ${persen(sm.b, sm.t)} dari ${sm.t.toLocaleString("id-ID")} jawaban</span>` : ""}</div>
      ${s.g.map(g => `<a class="kel" href="#/latihan/${g}"><span class="nm">${KEL[g][0]}</span><span class="angka">${st[g].t ? `<b>${persen(st[g].b, st[g].t)}</b>${tren(st[g], st[g].lalu)} <span class="redup kecil">${st[g].b}/${st[g].t}</span>` : '<span class="redup">–</span>'}</span>${meter(st[g].b, st[g].t)}</a>`).join("")}</section>`; }).join("")}</div>
    ${lemah ? `<div class="pita"><p><b>${KEL[lemah][0]}</b> paling rendah saat ini, ${persen(st[lemah].b, st[lemah].t)} benar.</p><a class="tbl" href="#/latihan/${lemah}">Latih kelompok ini</a></div>` : ""}
    <p class="redup kecil">Persentase dihitung dari jawaban terbaru saja: 50 terakhir tiap kelompok, atau 30 untuk kelompok yang berisi 15 soal per paket. ▲▼ adalah selisih poin dari jawaban sebelum itu. Di mode paket, soal yang dikosongkan dihitung salah.${ada ? ` Target waktu tes: ${SUB.map(s => `${s.nm} ${Math.round(MENIT * 60 / jumlah(s))} detik`).join(", ")} per soal.` : ""}</p>
  </section>
  ${D.hasil.length ? `<section class="kisi" style="grid-template-columns:none"><h2>Riwayat paket</h2><div class="lembar gulir"><table><thead><tr><th>Tanggal</th><th>Paket</th><th class="n">Benar</th><th class="n">Nilai</th><th class="n">Waktu</th><th></th></tr></thead><tbody>${D.hasil.map((h, i) => `<tr><td>${tgl(h.t)}</td><td>Paket ${h.p + 1} ${SUB[h.s].nm}</td><td class="n angka">${h.b}/${h.j.length}</td><td class="n angka"><b>${persen(h.b, h.j.length)}</b></td><td class="n angka">${lama(h.d)}</td><td><a href="#/hasil/${i}">Pembahasan</a></td></tr>`).reverse().join("")}</tbody></table></div></section>` : ""}
  <section class="kisi" style="grid-template-columns:none"><h2>Data progres</h2><p class="redup kecil" style="max-width:62ch">Progres tersimpan di browser ini saja. Ekspor lalu impor berkasnya untuk pindah perangkat.</p><div class="baris"><button class="tbl" id="eks">Ekspor progres</button><button class="tbl" id="imp">Impor progres</button><button class="tbl bahaya" id="hps">Hapus semua</button><input type="file" id="berkas" accept=".json,application/json" hidden></div></section>`);
  document.querySelectorAll("[data-s]").forEach(b => b.onclick = () => { saring = b.dataset.s; dashboard(); $(`[data-s=${saring}]`).focus(); });
  $("#eks").onclick = () => { const u = URL.createObjectURL(new Blob([JSON.stringify(D)], { type: "application/json" })), l = document.createElement("a"); l.href = u; l.download = `progres-tpa-${new Date().toISOString().slice(0, 10)}.json`; l.click(); setTimeout(() => URL.revokeObjectURL(u), 1000); };
  $("#imp").onclick = () => $("#berkas").click();
  $("#berkas").onchange = async e => {
    const f = e.target.files[0]; if (!f) return; let x = null; try { x = JSON.parse(await f.text()); } catch {}
    e.target.value = "";
    if (!sahih(x)) return dialog(`<h2>Berkas tidak dapat dibaca</h2><p>Pilih berkas .json hasil “Ekspor progres” dari aplikasi ini.</p><div><button class="tbl utama" data-tutup>Tutup</button></div>`);
    tanya("Ganti progres di perangkat ini?", `Berkas berisi ${x.log.length} jawaban. Progres yang ada di sini (${D.log.length} jawaban) akan diganti.`, "Ganti progres", () => { D = x; simpan(); rute(); });
  };
  $("#hps").onclick = () => tanya("Hapus semua progres?", "Riwayat, jawaban, dan paket yang sedang berjalan akan hilang dan tidak bisa dikembalikan.", "Hapus semua", () => { D = kosong(); simpan(); rute(); }, 1);
}
const pitaLanjut = a => `<div class="pita"><p><b>Paket ${a.p + 1} ${SUB[a.s].nm}</b> sedang berjalan. ${a.j.filter(x => x >= 0).length} dari ${a.j.length} soal terjawab, sisa ${Math.max(0, Math.ceil((a.akhir - Date.now()) / 60000))} menit.</p><a class="tbl utama" href="#/ujian">Lanjutkan</a></div>`;

// ───────── Mode 1: paket soal ─────────
function daftarPaket() {
  const hs = {}; D.hasil.forEach(h => { const k = h.s + "." + h.p; hs[k] = Math.max(hs[k] ?? 0, h.b / h.j.length); });
  halaman("#/paket", `<header class="kepala"><h1>Paket Soal</h1><p class="redup">Pilih satu sub tes. Waktunya ${MENIT} menit dan terus berjalan walaupun halaman ditutup. Pembahasan terbuka setelah selesai.</p></header>
  ${D.aktif ? pitaLanjut(D.aktif) : ""}
  <div class="paket">${Array.from({ length: 10 }, (_, p) => `<section class="lembar"><h2>Paket ${p + 1}</h2><div class="tiga">${SUB.map((s, i) => { const x = hs[i + "." + p]; return `<button data-p="${p}" data-i="${i}" class="${x != null ? "sdh" : ""}">${s.nm}<small>${x != null ? "Terbaik " + Math.round(x * 100) + "%" : jumlah(s) + " soal"}</small></button>`; }).join("")}</div></section>`).join("")}</div>`);
  document.querySelectorAll("[data-p]").forEach(b => b.onclick = () => {
    const p = +b.dataset.p, i = +b.dataset.i, s = SUB[i];
    if (D.aktif && D.aktif.p === p && D.aktif.s === i) return location.hash = "#/ujian";
    dialog(`<h2>Paket ${p + 1}: ${s.nm}</h2><table><tbody>${s.g.map(g => `<tr><td>${KEL[g][0]}</td><td class="n angka">${KEL[g][1]} soal</td></tr>`).join("")}<tr><td><b>Jumlah</b></td><td class="n angka"><b>${jumlah(s)} soal, ${MENIT} menit</b></td></tr></tbody></table>${D.aktif ? `<p>Paket ${D.aktif.p + 1} ${SUB[D.aktif.s].nm} masih berjalan. Memulai paket ini akan membuangnya tanpa dinilai.</p>` : ""}<div class="baris"><button class="tbl utama" id="mulai">Mulai ${MENIT} menit</button><button class="tbl" data-tutup>Batal</button></div>`);
    $("#mulai").onclick = () => { const n = jumlah(s), t = Date.now(); D.aktif = { s: i, p, mulai: t, akhir: t + MENIT * 60000, i: 0, j: Array(n).fill(-1), r: Array(n).fill(0), w: Array(n).fill(0) }; simpan(); dlg.close(); location.hash = "#/ujian"; };
  });
}

let detak = null, bersih = null; // pewaktu dan pembersih halaman yang aktif
async function ujian() {
  const a = D.aktif; if (!a) return location.replace("#/paket");
  const Q = await soalPaket(a.s, a.p); if (D.aktif !== a || location.hash !== "#/ujian") return;
  let masuk = Date.now();
  const catat = () => { const t = Math.min(Date.now(), a.akhir); if (!document.hidden && t > masuk) a.w[a.i] += (t - masuk) / 1000; masuk = Date.now(); };
  const selesai = () => {
    if (D.aktif !== a) return; catat();
    const t = Math.min(Date.now(), a.akhir), k = SUB[a.s].g.map(() => [0, 0]); let b = 0;
    Q.forEach((x, i) => { const ok = +(a.j[i] === x.q.a); b += ok; const z = k[SUB[a.s].g.indexOf(x.g)]; z[0] += ok; z[1]++; D.log.push([t, 0, GI.indexOf(x.g), a.p, x.n, a.j[i], ok, Math.round(a.w[i])]); });
    D.hasil.push({ t, s: a.s, p: a.p, j: a.j, b, k, d: Math.round((t - a.mulai) / 1000) }); D.aktif = null; simpan(); if (dlg.open) dlg.close();
    location.replace("#/hasil/" + (D.hasil.length - 1));
  };
  if (Date.now() >= a.akhir) return selesai();
  const pindah = i => { if (i < 0 || i >= Q.length) return; catat(); a.i = i; simpan(); gambar(); };
  const kirim = () => { const ks = a.j.filter(x => x < 0).length; tanya("Selesaikan paket ini?", `${ks ? `${ks} soal belum dijawab dan akan dihitung salah. ` : "Semua soal sudah dijawab. "}Sisa waktu ${lama((a.akhir - Date.now()) / 1000)}.`, "Selesai dan nilai", selesai); };
  const pilih = o => { if (o >= Q[a.i].q.o.length) return; a.j[a.i] = a.j[a.i] === o ? -1 : o; simpan(); gambar(true); };
  const lembar = () => {
    let i = 0;
    dialog(`<div class="baris antara"><h2>Lembar jawaban</h2><button class="ikon" data-tutup aria-label="Tutup">${I.tutup}</button></div><p class="kecil redup">Lingkaran penuh sudah dijawab, garis putus-putus ditandai ragu.</p>${SUB[a.s].g.map(g => `<section class="daftar" style="grid-template-columns:none"><h3>${KEL[g][0]}</h3><div class="ljk">${Array.from({ length: KEL[g][1] }, () => { const n = i++; return `<button data-n="${n}" class="${a.j[n] >= 0 ? "isi " : ""}${a.r[n] ? "rg " : ""}${n === a.i ? "kini" : ""}" aria-label="Soal ${n + 1}${a.j[n] >= 0 ? ", dijawab" : ", kosong"}${a.r[n] ? ", ragu" : ""}">${n + 1}</button>`; }).join("")}</div></section>`).join("")}<button class="tbl utama" id="kirim">Selesaikan paket</button>`);
    dlg.querySelectorAll("[data-n]").forEach(b => b.onclick = () => { dlg.close(); pindah(+b.dataset.n); });
    $("#kirim").onclick = kirim;
  };
  const gambar = tetap => {
    const x = Q[a.i], y = scrollY, akhir = a.i === Q.length - 1;
    bingkai({ judul: `Paket ${a.p + 1} ${SUB[a.s].nm}`, anak: `Soal ${a.i + 1} dari ${Q.length}, ${KEL[x.g][0]}`, kanan: `<span class="jam angka" role="timer" aria-label="Sisa waktu"></span><button class="ikon" id="lbr" aria-label="Lembar jawaban">${I.kisi}</button>`, x, pilihan: a.j[a.i],
      bawah: `<button class="tbl" id="sblm" ${a.i ? "" : "disabled"}>Sebelumnya</button><button class="tbl ragu" id="rg" aria-pressed="${!!a.r[a.i]}">Ragu</button><button class="tbl utama" id="lanjut">${akhir ? "Selesai" : "Berikutnya"}</button>`, keluar: "#/paket" }, tetap ? y : 0);
    pasangOpsi(pilih); $("#sblm").onclick = () => pindah(a.i - 1); $("#lanjut").onclick = () => akhir ? kirim() : pindah(a.i + 1); $("#lbr").onclick = lembar;
    $("#rg").onclick = () => { a.r[a.i] ^= 1; simpan(); gambar(true); }; jam();
  };
  const jam = () => { const s = (a.akhir - Date.now()) / 1000, e = $(".jam"); if (s <= 0) return selesai(); if (e) { e.textContent = lama(s); e.classList.toggle("gawat", s < 300); } };
  const lihat = () => { if (document.hidden) { const t = Math.min(Date.now(), a.akhir); a.w[a.i] += Math.max(0, t - masuk) / 1000; simpan(); } masuk = Date.now(); };
  document.addEventListener("visibilitychange", lihat);
  detak = setInterval(jam, 500);
  bersih = () => { document.removeEventListener("visibilitychange", lihat); if (D.aktif === a) { catat(); simpan(); } };
  tombol = { pilih, kiri: () => pindah(a.i - 1), kanan: () => pindah(a.i + 1) };
  gambar();
}

// ───────── Tampilan soal bersama ─────────
const teksTerbuka = new Map();
function badanSoal(x, pilihan, buka) {
  const q = x.q;
  const fig = q.svg ? Array.isArray(q.svg) ? `<div class="fig seri${q.grid ? " g3" : ""}">${q.svg.map(s => s === "?" ? '<span class="tny">?</span>' : s).join("")}</div>` : `<div class="fig" style="--w:${+(q.svg.match(/data-w="(\d+)"/) || [])[1] || 100}">${q.svg}</div>` : "";
  return { teks: q.ctx ? `<details class="teks" ${teksTerbuka.get(q.ctx) === false ? "" : "open"}><summary>${x.g === "analitis" ? "Keterangan soal" : "Bacaan"}</summary><p>${esc(q.ctx)}</p></details>` : "",
    soal: `<section class="soal"><div class="tanya">${esc(q.q)}</div>${fig}${q.pq ? `<div class="pq"><div><b>P</b>${esc(q.pq[0])}</div><div><b>Q</b>${esc(q.pq[1])}</div></div>` : ""}
    <div class="opsi${q.osvg ? " gbr" : ""}">${q.o.map((o, i) => { const c = buka ? i === q.a ? "btl" : i === pilihan ? "slh" : "" : ""; return `<button data-o="${i}" ${buka ? "disabled" : ""} aria-pressed="${i === pilihan}" class="${i === pilihan ? "pilih " : ""}${c}"><span class="bulat">${HURUF[i]}</span>${q.osvg ? o : `<span>${esc(o)}</span>`}${c ? `<span class="tanda">${c === "btl" ? "✓ Kunci" : "✗ Jawabanmu"}</span>` : ""}</button>`; }).join("")}</div>
    ${buka ? `<div class="bahas" id="bahas" role="status"><b>${pilihan === q.a ? "Benar." : pilihan < 0 ? `Tidak dijawab. Kunci: ${HURUF[q.a]}.` : `Belum tepat. Kunci: ${HURUF[q.a]}.`}</b>${esc(q.e)}</div>` : ""}</section>` };
}
function bingkai({ judul, anak, kanan = "", x, pilihan, buka, bawah, keluar }, y = 0) {
  const b = badanSoal(x, pilihan, buka);
  app.innerHTML = `<header class="bar"><div><a class="ikon" href="${keluar}" aria-label="Keluar" style="color:inherit">${I.tutup}</a><div class="jdl">${judul}<small class="angka">${anak}</small></div>${kanan}${tema()}</div></header><main class="kerja${b.teks ? " dua" : ""}">${b.teks}${b.soal}</main><footer class="bawah"><div>${bawah}</div></footer>`;
  const t = $("details.teks"); if (t) t.ontoggle = () => teksTerbuka.set(x.q.ctx, t.open);
  scrollTo(0, y);
}
const pasangOpsi = fn => document.querySelectorAll("[data-o]").forEach(b => b.onclick = () => { const o = +b.dataset.o; fn(o); $(`[data-o="${o}"]`)?.focus({ preventScroll: true }); });

// ───────── Hasil dan pembahasan paket ─────────
async function hasil(i, n) {
  const h = D.hasil[i]; if (!h) return location.replace("#/");
  if (n != null) return tinjau(h, i, n);
  const s = SUB[h.s]; let c = 0; const Q = await soalPaket(h.s, h.p); if (location.hash !== "#/hasil/" + i) return;
  halaman("", `<header class="kepala"><h1>Hasil Paket ${h.p + 1} ${s.nm}</h1><p class="redup">${tgl(h.t)}, dikerjakan dalam ${lama(h.d)}.</p></header>
  <section class="lembar"><div class="sub-atas"><span class="besar angka">${persen(h.b, h.j.length)}</span><p class="angka">${h.b} benar, ${h.j.filter((x, k) => x >= 0 && x !== Q[k].q.a).length} salah, ${h.j.filter(x => x < 0).length} kosong</p>${meter(h.b, h.j.length)}</div>${s.g.map((g, k) => `<a class="kel" href="#/latihan/${g}"><span class="nm">${KEL[g][0]}</span><span class="angka"><b>${persen(...h.k[k])}</b> <span class="redup kecil">${h.k[k][0]}/${h.k[k][1]}</span></span>${meter(...h.k[k])}</a>`).join("")}</section>
  <section class="kisi" style="grid-template-columns:none"><h2>Pembahasan</h2><p class="redup kecil">Ketuk nomor untuk membuka pembahasannya. Garis putus-putus berarti salah, abu-abu berarti kosong.</p>${s.g.map(g => `<div class="daftar" style="grid-template-columns:none"><h3>${KEL[g][0]}</h3><div class="ljk">${Array.from({ length: KEL[g][1] }, () => { const k = c++, j = h.j[k], st = j < 0 ? "ks" : j === Q[k].q.a ? "bn" : "sl"; return `<button data-n="${k}" class="${st}" aria-label="Soal ${k + 1}, ${{ ks: "kosong", bn: "benar", sl: "salah" }[st]}">${k + 1}</button>`; }).join("")}</div></div>`).join("")}</section>
  <div class="baris"><a class="tbl utama" href="#/paket">Kerjakan paket lain</a><a class="tbl" href="#/">Ke dashboard</a></div>`);
  document.querySelectorAll("[data-n]").forEach(b => b.onclick = () => location.hash = `#/hasil/${i}/${b.dataset.n}`);
}
async function tinjau(h, i, n) {
  const ini = location.hash, Q = await soalPaket(h.s, h.p); if (location.hash !== ini) return; if (!Q[n]) return location.replace("#/hasil/" + i);
  const ke = k => { if (Q[k]) location.replace(`#/hasil/${i}/${k}`); };
  bingkai({ judul: `Pembahasan Paket ${h.p + 1} ${SUB[h.s].nm}`, anak: `Soal ${n + 1} dari ${Q.length}, ${KEL[Q[n].g][0]}`, x: Q[n], pilihan: h.j[n], buka: true, keluar: "#/hasil/" + i, bawah: `<button class="tbl" id="a" ${n ? "" : "disabled"}>Sebelumnya</button><button class="tbl utama" id="b" ${n < Q.length - 1 ? "" : "disabled"}>Berikutnya</button>` });
  $("#a").onclick = () => ke(n - 1); $("#b").onclick = () => ke(n + 1); tombol = { kiri: () => ke(n - 1), kanan: () => ke(n + 1) };
}

// ───────── Mode 2: latihan per kelompok ─────────
function daftarKelompok() {
  const st = statistik("semua");
  halaman("#/latihan", `<header class="kepala"><h1>Latihan per Kelompok</h1><p class="redup">Tanpa batas waktu. Pembahasan langsung muncul setelah setiap jawaban.</p></header>${SUB.map(s => `<section class="kisi" style="grid-template-columns:none;gap:10px"><h2>${s.nm}</h2><div class="daftar">${s.g.map(g => `<a class="butir" href="#/latihan/${g}"><b>${KEL[g][0]}</b><span class="angka">${st[g].t ? persen(st[g].b, st[g].t) : `<span class="redup kecil">${KEL[g][1] * 10} soal</span>`}</span>${meter(st[g].b, st[g].t)}</a>`).join("")}</div></section>`).join("")}`);
}
const maju = (g, p) => { const k = GI.indexOf(g), sejak = D.putaran[g + p] || 0, m = new Map(); for (const e of D.log) if (e[1] && e[2] === k && e[3] === p && e[0] > sejak) m.set(e[4], e[6]); return m; };
function kelompok(g) {
  if (!KEL[g]) return location.replace("#/latihan");
  const k = GI.indexOf(g), N = KEL[g][1], akh = terakhir(), sim = new Set(D.hasil.filter(h => SUB[h.s].g.includes(g)).map(h => h.p));
  const salah = [...akh.values()].filter(e => e[2] === k && !e[6]).map(e => [e[3], e[4]]);
  const baru = []; const urut = [...Array(10).keys()].sort((a, b) => sim.has(b) - sim.has(a) || b - a);
  for (const p of urut) for (let n = 0; n < N; n++) if (!akh.has(`${k}.${p}.${n}`)) baru.push([p, n]);
  halaman("#/latihan", `<header class="kepala"><p class="kecil"><a href="#/latihan">Semua kelompok</a></p><h1>${KEL[g][0]}</h1><p class="redup">Set 1–10 memakai soal yang sama dengan Paket 1–10. Kalau ingin simulasi yang murni, kerjakan paketnya dahulu.</p></header>
  <div class="baris"><button class="tbl utama" id="br" ${baru.length ? "" : "disabled"}>10 soal baru</button><button class="tbl" id="sl" ${salah.length ? "" : "disabled"}>Ulangi yang salah (${salah.length})</button></div>
  <section class="kisi" style="grid-template-columns:none;gap:10px"><h2>Pilih set</h2><div class="daftar">${Array.from({ length: 10 }, (_, p) => { const m = maju(g, p), b = [...m.values()].filter(Boolean).length; return `<button class="butir" data-p="${p}"><span><b>Set ${p + 1}</b>${sim.has(p) ? ' <span class="redup kecil">paket sudah dikerjakan</span>' : ""}</span><span class="angka kecil">${m.size === N ? `<b>${persen(b, N)}</b> selesai` : m.size ? `${m.size}/${N}` : `<span class="redup">${N} soal</span>`}</span>${meter(m.size, N)}</button>`; }).join("")}</div></section>`);
  $("#br").onclick = () => latihan(g, "Soal baru", baru.slice(0, 10)); $("#sl").onclick = () => latihan(g, "Ulangi yang salah", salah.slice(0, 25));
  document.querySelectorAll("[data-p]").forEach(b => b.onclick = () => {
    const p = +b.dataset.p, m = maju(g, p), semua = Array.from({ length: N }, (_, n) => [p, n]);
    if (m.size === N) tanya(`Ulangi Set ${p + 1}?`, "Set ini sudah selesai. Mengulang akan memulai dari soal 1; riwayat nilainya tetap tersimpan.", "Mulai dari awal", () => { D.putaran[g + p] = Date.now(); simpan(); latihan(g, `Set ${p + 1}`, semua); });
    else latihan(g, `Set ${p + 1}`, semua.filter(([, n]) => !m.has(n)), N);
  });
}
let sesi = null;
function latihan(g, judul, daftar, dari) { sesi = { g, judul, daftar, dari: dari || daftar.length, i: 0, j: [], b: 0 }; location.hash = "#/sesi"; }
async function jalanLatihan() {
  const s = sesi; if (!s) return location.replace("#/latihan");
  const B = await muat(s.g); if (sesi !== s || location.hash !== "#/sesi") return;
  let masuk = Date.now(); const geser = s.dari - s.daftar.length;
  const gambar = y => {
    if (s.i >= s.daftar.length) return tamat();
    const [p, n] = s.daftar[s.i], x = { q: B[p][n], g: s.g, p, n }, sdh = s.j[s.i] != null;
    bingkai({ judul: KEL[s.g][0], anak: `${s.judul}, soal ${geser + s.i + 1} dari ${s.dari}`, kanan: s.j.length ? `<span class="kecil angka" aria-label="Skor sesi ini">${s.b}/${s.j.length} benar</span>` : "", x, pilihan: s.j[s.i] ?? -1, buka: sdh, keluar: "#/latihan/" + s.g,
      bawah: `<button class="tbl utama" id="lanjut" ${sdh ? "" : "disabled"}>${sdh ? s.i === s.daftar.length - 1 ? "Lihat hasil" : "Soal berikutnya" : "Pilih jawaban"}</button>` }, y);
    $("#lanjut").onclick = lanjut;
    if (!sdh) pasangOpsi(jawab); else if (y != null) { const r = $("#bahas").getBoundingClientRect(), bw = innerHeight - 84; if (r.bottom > bw) scrollBy({ top: Math.min(r.bottom - bw + 12, r.top - 80), behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); $("#lanjut").focus({ preventScroll: true }); }
  };
  const jawab = o => {
    const [p, n] = s.daftar[s.i], q = B[p][n]; if (s.j[s.i] != null || o >= q.o.length) return;
    const ok = +(o === q.a); s.j[s.i] = o; s.b += ok; D.log.push([Date.now(), 1, GI.indexOf(s.g), p, n, o, ok, Math.min(600, Math.round((Date.now() - masuk) / 1000))]); simpan(); gambar(scrollY);
  };
  const lanjut = () => { if (s.j[s.i] == null) return; s.i++; masuk = Date.now(); gambar(); };
  const tamat = () => { tombol = {}; halaman("#/latihan", `<header class="kepala"><h1>${s.judul} selesai</h1><p class="redup">${KEL[s.g][0]}</p></header><section class="lembar"><div class="sub-atas" style="border:0;padding:0"><span class="besar angka">${persen(s.b, s.j.length)}</span><p>${s.b} benar dari ${s.j.length} soal pada sesi ini.</p>${meter(s.b, s.j.length)}</div></section><div class="baris"><a class="tbl utama" href="#/latihan/${s.g}">Lanjut berlatih</a><a class="tbl" href="#/">Ke dashboard</a></div>`); scrollTo(0, 0); };
  tombol = { pilih: jawab, kanan: lanjut }; gambar();
}

// ───────── Tema ─────────
const segarkanTema = () => { pakaiTema(); $(".tema")?.setAttribute("aria-checked", document.documentElement.dataset.tema === "gelap"); };
app.addEventListener("click", e => {
  if (!e.target.closest(".tema")) return;
  const t = document.documentElement.dataset.tema === "gelap" ? "terang" : "gelap";
  try { localStorage.setItem("tpa.tema", t); } catch {}
  segarkanTema(); document.documentElement.dataset.tema = t; $(".tema").setAttribute("aria-checked", t === "gelap");
});
matchMedia("(prefers-color-scheme:dark)").addEventListener("change", segarkanTema);
addEventListener("storage", e => { if (e.key === "tpa.tema") segarkanTema(); });

// ───────── Papan ketik dan rute ─────────
let tombol = {};
addEventListener("keydown", e => {
  if (dlg.open || e.ctrlKey || e.metaKey || e.altKey) return;
  const k = e.key.toUpperCase(), i = k.length === 1 ? HURUF.indexOf(k) >= 0 ? HURUF.indexOf(k) : "12345".indexOf(k) : -1;
  if (i >= 0 && tombol.pilih) tombol.pilih(i); else if (e.key === "ArrowLeft") tombol.kiri?.(); else if (e.key === "ArrowRight") tombol.kanan?.();
});
async function rute() {
  clearInterval(detak); bersih?.(); bersih = null; tombol = {}; if (dlg.open) dlg.close();
  const [, a, b, c] = location.hash.split("/"); scrollTo(0, 0);
  if (D.aktif && Date.now() >= D.aktif.akhir && a !== "ujian") return location.replace("#/ujian"); // waktu habis saat halaman tertutup
  try {
    if (a === "paket") daftarPaket(); else if (a === "ujian") await ujian(); else if (a === "hasil") await hasil(+b, c == null ? null : +c);
    else if (a === "latihan") b ? kelompok(b) : daftarKelompok(); else if (a === "sesi") await jalanLatihan(); else dashboard();
  } catch (e) { console.error(e); halaman("", `<header class="kepala"><h1>Soal gagal dimuat</h1><p>Periksa sambungan internet, lalu coba lagi.</p></header><div><button class="tbl utama" onclick="location.reload()">Coba lagi</button></div>`); }
}
addEventListener("hashchange", rute); rute();
if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js");
