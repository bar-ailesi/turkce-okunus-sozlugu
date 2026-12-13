/* Türkçe okunuş çevirici — tarayıcı/Node sürümü (Bar Evreni, Apache-2.0).
   okut.py ile aynı kurallar. Sözlük okunus.csv dosyasından okunur. Metin hiçbir yere gönderilmez. */
(function (dis) {
'use strict';
const SURUM = '1.0';
const HARF = 'A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîûÉéÈèËëÀàÁáÄäÅåÆæØøÓóÒòÔôÕõÍíÌìÏïÚúÙùÑñ';
const BIR = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz'];
const ON = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan'];
const BUYUK = [[10n ** 18n, 'kentilyon'], [10n ** 15n, 'katrilyon'], [10n ** 12n, 'trilyon'],
  [10n ** 9n, 'milyar'], [10n ** 6n, 'milyon'], [10n ** 3n, 'bin']];
const AYLAR = ['', 'ocak', 'şubat', 'mart', 'nisan', 'mayıs', 'haziran', 'temmuz', 'ağustos', 'eylül', 'ekim', 'kasım', 'aralık'];
const UNLU = 'aıoueiöü';
const kac = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

function ucBasamak(n) {
  const y = Math.floor(n / 100), o = Math.floor(n / 10) % 10, b = n % 10, s = [];
  if (y) s.push(y === 1 ? 'yüz' : BIR[y] + ' yüz');
  if (o) s.push(ON[o]);
  if (b) s.push(BIR[b]);
  return s.join(' ');
}
function sayi(girdi) {
  let n = BigInt(String(girdi).replace(/^\+/, ''));
  if (n === 0n) return 'sıfır';
  if (n < 0n) return 'eksi ' + sayi(-n);
  const s = [];
  for (const [deger, ad] of BUYUK) {
    if (n >= deger) {
      const k = n / deger; n %= deger;
      if (deger === 1000n && k === 1n) s.push(ad);
      else if (k < 1000n) s.push(ucBasamak(Number(k)) + ' ' + ad);
      else s.push(sayi(k) + ' ' + ad);
    }
  }
  if (n) s.push(ucBasamak(Number(n)));
  return s.join(' ');
}
function sonUnlu(s) { for (let i = s.length - 1; i >= 0; i--) if (UNLU.includes(s[i])) return s[i]; return 'e'; }
function sira(n) {
  let s = sayi(n);
  if (s.endsWith('dört')) s = s.slice(0, -1) + 'd';
  let ek = { a: 'ıncı', ı: 'ıncı', e: 'inci', i: 'inci', o: 'uncu', u: 'uncu', ö: 'üncü', ü: 'üncü' }[sonUnlu(s)];
  if (UNLU.includes(s[s.length - 1])) ek = ek.slice(1);
  return s + ek;
}
function ondalik(o) {
  const kalan = o.replace(/^0+/, ''), bas = o.length - kalan.length;
  return Array(bas).fill('sıfır').concat(kalan ? [sayi(kalan)] : []).join(' ');
}
function rakamMetni(t) {
  if (/^\d{1,3}(\.\d{3})+$/.test(t)) return sayi(t.replace(/\./g, ''));
  if (t.includes(',')) { const i = t.indexOf(','); return rakamMetni(t.slice(0, i)) + ' virgül ' + ondalik(t.slice(i + 1)); }
  if (t.includes('.')) { const i = t.indexOf('.'); return rakamMetni(t.slice(0, i)) + ' nokta ' + ondalik(t.slice(i + 1)); }
  return sayi(t);
}
const YUMUSA = { p: 'b', ç: 'c', t: 'd', k: 'ğ' };
const hece = s => [...s].filter(h => 'aıoueiöüâîû'.includes(h)).length;
function ekBagla(govde, ek, yumusat = true) {
  if (yumusat && ek && UNLU.includes(ek[0]) && hece(govde) > 1 && YUMUSA[govde[govde.length - 1]]) {
    govde = govde.endsWith('nk') ? govde.slice(0, -1) + 'g' : govde.slice(0, -1) + YUMUSA[govde[govde.length - 1]];
  }
  return govde + ek;
}
function sayiEk(s, ek) { if (ek && UNLU.includes(ek[0]) && s.endsWith('dört')) s = s.slice(0, -1) + 'd'; return s + ek; }
const kucuk = s => s.replace(/İ/g, 'i').replace(/I/g, 'ı').toLowerCase();

function csvOku(metin) {
  const satirlar = [], alan = [];
  let hucre = '', tirnak = false, satir = [];
  for (let i = 0; i < metin.length; i++) {
    const c = metin[i];
    if (tirnak) { if (c === '"') { if (metin[i + 1] === '"') { hucre += '"'; i++; } else tirnak = false; } else hucre += c; }
    else if (c === '"') tirnak = true;
    else if (c === ',') { satir.push(hucre); hucre = ''; }
    else if (c === '\n' || c === '\r') { if (c === '\r' && metin[i + 1] === '\n') i++; satir.push(hucre); hucre = ''; if (satir.length > 1 || satir[0]) satirlar.push(satir); satir = []; }
    else hucre += c;
  }
  if (hucre || satir.length) { satir.push(hucre); satirlar.push(satir); }
  const bas = satirlar.shift();
  return satirlar.map(s => Object.fromEntries(bas.map((b, i) => [b, s[i] ?? ''])));
}

class Okuyucu {
  constructor(satirlar) {
    this.genel = []; this.sayidanSonra = [];
    const sirali = [...satirlar].sort((a, b) => [...b.yazim].length - [...a.yazim].length);
    for (const r of sirali) {
      const y = r.yazim, o = r.okunus, n = r.not || '';
      if (y === '%') continue;
      if (n.includes('sayıdan sonra')) {
        this.sayidanSonra.push([new RegExp('(?<=\\d)(\\s?)' + kac(y) + '(?![' + HARF + '\\d])', 'gu'), o]);
        continue;
      }
      let bas = y[0] !== '.' ? '(?<![' + HARF + '\\d])' : '(?<=[' + HARF + '\\d])';
      if ('°₺$€£¥₽₿‰²³×±≈≥≤@'.includes(y[0])) bas = '';
      const son = y[y.length - 1] !== "'" ? '(?![' + HARF + '\\d])' : '';
      this.genel.push([new RegExp(bas + kac(y) + son, 'gu'), o]);
    }
  }
  okut(metin) {
    let m = String(metin);
    m = m.replace(/([$€£₺¥₽])\s?(\d[\d.,]*\d|\d)/g, (t, s, n) => n + ' ' + s);
    m = m.replace(/(?<![\d.])(\d{1,2})[./](\d{1,2})[./](\d{4})(?!\d)/g, (t, g, a, y) =>
      (+a >= 1 && +a <= 12) ? sayi(g) + ' ' + AYLAR[+a] + ' ' + sayi(y) : t);
    m = m.replace(/(?<![\d:])([01]?\d|2[0-3]):([0-5]\d)(?![\d:])/g, (t, s, d) =>
      sayi(s) + (d === '00' ? '' : ' ' + (d[0] === '0' ? 'sıfır ' + sayi(d[1]) : sayi(d))));
    m = m.replace(/%\s?(\d[\d.,]*\d|\d)/g, (t, n) => 'yüzde ' + rakamMetni(n));
    m = m.replace(/‰\s?(\d[\d.,]*\d|\d)/g, (t, n) => 'binde ' + rakamMetni(n));
    for (const [d, o] of this.sayidanSonra) m = m.replace(d, (t, b) => b + o);
    for (const [d, o] of this.genel) {
      const once = m;
      m = m.replace(d, (...a) => { const i = a[a.length - 2]; return (i && /[\p{L}\p{N}]/u.test(once[i - 1]) ? ' ' : '') + o; });
    }
    m = m.replace(new RegExp('([' + HARF + "]+)['’]([a-zçğıöşü]+)", 'gu'), (t, g, ek) =>
      g[0] === g[0].toUpperCase() && g[0] !== g[0].toLowerCase() ? ekBagla(kucuk(g), ek) : t);
    m = m.replace(/(?<![\d.,])(\d+)\.(?=\s+[a-zçğıöşü])/gu, (t, n) => sira(n));
    m = m.replace(/(?<![\d.,])(\d[\d.,]*\d|\d)['’]([a-zçğıöşü]+)/gu, (t, n, ek) => sayiEk(rakamMetni(n), ek));
    m = m.replace(/(?<![\p{L}\p{N}_\d])-(\d)/gu, 'eksi $1');
    m = m.replace(new RegExp('(?<![\\d' + HARF + '])(\\d{1,3}(?:\\.\\d{3})+(?:,\\d+)?|\\d+(?:[.,]\\d+)?)(?!\\d)', 'gu'), (t, n) => rakamMetni(n));
    m = m.replace(new RegExp('([' + HARF + "])['’]([a-zçğıöşü]+)", 'gu'), '$1$2');
    return m.replace(/[ \t]{2,}/g, ' ');
  }
}
const api = { SURUM, sayi, sira, ekBagla, csvOku, Okuyucu,
  okuyucuKur: metinCsv => new Okuyucu(csvOku(metinCsv)) };
dis.TurkceOkunus = api;
if (typeof module !== 'undefined') module.exports = api;
})(typeof window !== 'undefined' ? window : globalThis);
