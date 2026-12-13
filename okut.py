# -*- coding: utf-8 -*-
"""Türkçe okunuş çevirici (Bar Evreni, açık kaynak).

Metni Türkçe bir sese (TTS) göndermeden önce okunacağı biçime çevirir:
  - okunus.csv sözlüğündeki marka, kısaltma, birim ve yabancı adlar ("ChatGPT" -> "çet ci pi ti")
  - sayılar ("1.250" -> "bin iki yüz elli", "3,5" -> "üç virgül beş")
  - yüzde, para ve sıra sayıları ("%59" -> "yüzde elli dokuz", "$5" -> "beş dolar", "21. yüzyıl" -> "yirmi birinci yüzyıl")
  - tarih ve saat ("13.12.2026" -> "on üç aralık iki bin yirmi altı", "14:05" -> "on dört sıfır beş")
  - kesme işaretli ekler ("Mehmet'e" -> "mehmede", "2026'da" -> "iki bin yirmi altıda")

Ekrandaki yazı ve altyazı değişmez; yalnız sese giden metin değişir.
Ek kütüphane gerekmez.

Kullanım:
    from okut import okut
    okut("ChatGPT'ye 13.12.2026 saat 14:05'te %59 indirimle 1.250 TL ödedim.")

Komut satırı:
    python okut.py "metin"      ya da      python okut.py < dosya.txt
"""
import csv
import os
import re
import sys

SURUM = "1.0"
_DIZIN = os.path.dirname(os.path.abspath(__file__))
_HARF = "A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîûÉéÈèËëÀàÁáÄäÅåÆæØøÓóÒòÔôÕõÍíÌìÏïÚúÙùÑñ"

# ---------------------------------------------------------------- sayılar
_BIR = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
_ON = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
_BUYUK = [(10 ** 18, "kentilyon"), (10 ** 15, "katrilyon"), (10 ** 12, "trilyon"),
          (10 ** 9, "milyar"), (10 ** 6, "milyon"), (10 ** 3, "bin")]
_AYLAR = ["", "ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz",
          "ağustos", "eylül", "ekim", "kasım", "aralık"]


def _uc_basamak(n):
    y, o, b = n // 100, (n // 10) % 10, n % 10
    s = []
    if y:
        s.append("yüz" if y == 1 else _BIR[y] + " yüz")
    if o:
        s.append(_ON[o])
    if b:
        s.append(_BIR[b])
    return " ".join(s)


def sayi(n):
    """Tam sayıyı Türkçe yazıya çevirir: 1250 -> "bin iki yüz elli"."""
    n = int(n)
    if n == 0:
        return "sıfır"
    if n < 0:
        return "eksi " + sayi(-n)
    s = []
    for deger, ad in _BUYUK:
        if n >= deger:
            k = n // deger
            n %= deger
            s.append(ad if (deger == 1000 and k == 1) else _uc_basamak(k) + " " + ad if k < 1000 else sayi(k) + " " + ad)
    if n:
        s.append(_uc_basamak(n))
    return " ".join(s)


def _unlu(s):
    for h in reversed(s):
        if h in "aıoueiöü":
            return h
    return "e"


def sira(n):
    """Sıra sayısı: 21 -> "yirmi birinci", 4 -> "dördüncü"."""
    s = sayi(n)
    if s.endswith("dört"):
        s = s[:-1] + "d"
    son = _unlu(s)
    ek = {"a": "ıncı", "ı": "ıncı", "e": "inci", "i": "inci", "o": "uncu", "u": "uncu", "ö": "üncü", "ü": "üncü"}[son]
    if s[-1] in "aıoueiöü":
        ek = ek[1:]
    return s + ek


def _rakam_metni(t):
    """'1.250.000' / '3,5' / '3.5' gibi bir sayı yazısını okur."""
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", t):
        return sayi(t.replace(".", ""))
    if "," in t:
        tam, ond = t.split(",", 1)
        return _rakam_metni(tam) + " virgül " + _ondalik(ond)
    if "." in t:
        tam, ond = t.split(".", 1)
        return _rakam_metni(tam) + " nokta " + _ondalik(ond)
    return sayi(t)


def _ondalik(ond):
    bas = len(ond) - len(ond.lstrip("0"))
    kalan = ond.lstrip("0")
    return " ".join(["sıfır"] * bas + ([sayi(kalan)] if kalan else []))


# ---------------------------------------------------------------- kesme işareti
_YUMUSA = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}


def _hece(s):
    return sum(1 for h in s if h in "aıoueiöüâîû")


def ek_bagla(govde, ek, yumusat=True):
    """Kesme işaretli eki gövdeye bağlar. Ünlüyle başlayan ekte, çok heceli gövdenin sonundaki
    p, ç, t, k okurken yumuşar (Mehmet'e -> mehmede; nk -> ng). Tek heceli gövde yumuşamaz (Türk'e -> türke)."""
    if yumusat and ek and ek[0] in "aıoueiöü" and _hece(govde) > 1 and govde[-1] in _YUMUSA:
        if govde.endswith("nk"):
            govde = govde[:-1] + "g"
        else:
            govde = govde[:-1] + _YUMUSA[govde[-1]]
    return govde + ek


def _sayi_ek(sayi_yazisi, ek):
    s = sayi_yazisi
    if ek and ek[0] in "aıoueiöü" and s.endswith("dört"):
        s = s[:-1] + "d"
    return s + ek


# ---------------------------------------------------------------- sözlük
def kucuk(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def sozluk_yukle(yol=None):
    yol = yol or os.path.join(_DIZIN, "okunus.csv")
    with open(yol, encoding="utf-8") as f:
        return list(csv.DictReader(f))


class Okuyucu:
    def __init__(self, satirlar=None):
        satirlar = satirlar if satirlar is not None else sozluk_yukle()
        self.genel, self.sayidan_sonra, self.ek_tablosu = [], [], {}
        for r in sorted(satirlar, key=lambda r: -len(r["yazim"])):
            y, o, n = r["yazim"], r["okunus"], r.get("not") or ""
            if y == "%":
                continue                                   # yüzde ayrıca işlenir
            if "sayıdan sonra" in n:
                self.sayidan_sonra.append((re.compile(r"(?<=\d)(\s?)" + re.escape(y) + r"(?![" + _HARF + r"\d])"), o))
                continue
            bas = r"(?<![" + _HARF + r"\d])" if y[0] not in "." else r"(?<=[" + _HARF + r"\d])"
            if y[0] in "°₺$€£¥₽₿‰²³×±≈≥≤@":
                bas = ""
            son = r"(?![" + _HARF + r"\d])" if y[-1] not in "'" else ""
            if "'" not in y:
                self.ek_tablosu[y] = o
            self.genel.append((re.compile(bas + re.escape(y) + son), o))

    def okut(self, metin):
        m = str(metin)
        # para: "$5" -> "5 dolar"; "₺150" -> "150 lira"
        m = re.sub(r"([$€£₺¥₽])\s?(\d[\d.,]*\d|\d)", lambda x: x.group(2) + " " + x.group(1), m)
        # tarih: 13.12.2026 / 13/12/2026
        m = re.sub(r"(?<![\d.])(\d{1,2})[./](\d{1,2})[./](\d{4})(?![\d])",
                   lambda x: (sayi(x.group(1)) + " " + _AYLAR[int(x.group(2))] + " " + sayi(x.group(3)))
                   if 1 <= int(x.group(2)) <= 12 else x.group(0), m)
        # saat: 14:05, 09.30'da değil (yalnız iki nokta üst üste)
        m = re.sub(r"(?<![\d:])([01]?\d|2[0-3]):([0-5]\d)(?![\d:])",
                   lambda x: sayi(x.group(1)) + ("" if x.group(2) == "00" else " " + (
                       "sıfır " + sayi(x.group(2)[1]) if x.group(2)[0] == "0" else sayi(x.group(2)))), m)
        # yüzde ve binde: %59, %3,5, %59'u
        m = re.sub(r"%\s?(\d[\d.,]*\d|\d)", lambda x: "yüzde " + _rakam_metni(x.group(1)), m)
        m = re.sub(r"‰\s?(\d[\d.,]*\d|\d)", lambda x: "binde " + _rakam_metni(x.group(1)), m)
        # sözlük: önce sayıdan sonra gelen birimler, sonra genel satırlar (uzundan kısaya)
        for desen, o in self.sayidan_sonra:
            m = desen.sub(lambda x, o=o: x.group(1) + o, m)
        for desen, o in self.genel:
            m = desen.sub(lambda x, o=o, t=m: (" " if x.start() and t[x.start() - 1].isalnum() else "") + o, m)
        # sözlükte olmayan kesme işaretli ad: "Zonguldak'a" -> "zonguldağa"
        m = re.sub(r"([" + _HARF + r"]+)['’]([a-zçğıöşü]+)",
                   lambda x: ek_bagla(kucuk(x.group(1)), x.group(2)) if x.group(1)[0].isupper() else x.group(0), m)
        # sıra sayısı: "21. yüzyıl" (sonrası küçük harfle başlıyorsa)
        m = re.sub(r"(?<![\d.,])(\d+)\.(?=\s+[a-zçğıöşü])", lambda x: sira(x.group(1)), m)
        # sayı + kesme eki: 2026'da, 4'e
        m = re.sub(r"(?<![\d.,])(\d[\d.,]*\d|\d)['’]([a-zçğıöşü]+)",
                   lambda x: _sayi_ek(_rakam_metni(x.group(1)), x.group(2)), m)
        # eksi sayı ve düz sayılar
        m = re.sub(r"(?<![\w\d])-(\d)", r"eksi \1", m)
        m = re.sub(r"(?<![\d" + _HARF + r"])(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:[.,]\d+)?)(?![\d])",
                   lambda x: _rakam_metni(x.group(1)), m)
        # kalan kesme işaretleri (sözlükten gelen ya da sayıdan dönen sözcükler): eki yumuşatmadan bağla
        m = re.sub(r"([" + _HARF + r"])['’]([a-zçğıöşü]+)", r"\1\2", m)
        return re.sub(r"[ \t]{2,}", " ", m)


_VARSAYILAN = None


def okut(metin):
    """Metni sese gidecek okunuşa çevirir (okunus.csv ile)."""
    global _VARSAYILAN
    if _VARSAYILAN is None:
        _VARSAYILAN = Okuyucu()
    return _VARSAYILAN.okut(metin)


if __name__ == "__main__":
    girdi = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read()
    print(okut(girdi))
