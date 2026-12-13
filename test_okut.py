# -*- coding: utf-8 -*-
"""python -m pytest -q  ya da  python test_okut.py"""
import csv
import os
from okut import okut, sayi, sira, ek_bagla

SAYI = [(0, "sıfır"), (7, "yedi"), (10, "on"), (19, "on dokuz"), (100, "yüz"), (101, "yüz bir"),
        (1000, "bin"), (1001, "bin bir"), (1250, "bin iki yüz elli"), (2026, "iki bin yirmi altı"),
        (10000, "on bin"), (100000, "yüz bin"), (1000000, "bir milyon"), (1250000, "bir milyon iki yüz elli bin"),
        (2000000000, "iki milyar"), (-5, "eksi beş")]
SIRA = [(1, "birinci"), (2, "ikinci"), (3, "üçüncü"), (4, "dördüncü"), (6, "altıncı"), (10, "onuncu"),
        (21, "yirmi birinci"), (40, "kırkıncı"), (100, "yüzüncü"), (1000, "bininci")]
EK = [("mehmet", "e", "mehmede"), ("zonguldak", "a", "zonguldağa"), ("türk", "e", "türke"),
      ("ahmet", "in", "ahmedin"), ("ankara", "ya", "ankaraya"), ("kıvanç", "a", "kıvanca"),
      ("aralık", "ta", "aralıkta"), ("denk", "e", "denke")]
METIN = [
    ("ChatGPT ve Claude", "çet ci pi ti ve klod"),
    ("ChatGPT'ye sordum", "çet ci pi tiye sordum"),
    ("%59 indirim", "yüzde elli dokuz indirim"),
    ("%3,5 faiz", "yüzde üç virgül beş faiz"),
    ("$5 ödedim", "beş dolar ödedim"),
    ("1.250 TL", "bin iki yüz elli te le"),
    ("13.12.2026 tarihinde", "on üç aralık iki bin yirmi altı tarihinde"),
    ("saat 14:05", "saat on dört sıfır beş"),
    ("saat 09:30", "saat dokuz otuz"),
    ("saat 20:00", "saat yirmi"),
    ("21. yüzyıl", "yirmi birinci yüzyıl"),
    ("2026'da", "iki bin yirmi altıda"),
    ("4'e böl", "dörde böl"),
    ("Mehmet'e söyle", "mehmede söyle"),
    ("Zonguldak'a gittik", "zonguldağa gittik"),
    ("5 km yürüdü", "beş kilometre yürüdü"),
    ("10 m", "on metre"),
    ("m harfi", "m harfi"),
    ("25°C", "yirmi beş santigrat derece"),
    ("3,5 kg", "üç virgül beş kilogram"),
    ("128 GB SSD", "yüz yirmi sekiz gigabayt es es di"),
    ("bosfour.com", "bosfour nokta kom"),
    ("iPhone'da WhatsApp", "ayfonda vatsap"),
    ("Siparişiniz yarın gelecek.", "Siparişiniz yarın gelecek."),
    ("-3 derece", "eksi üç derece"),
    ("€49,90, KDV dahil", "kırk dokuz virgül doksan avro, ka de ve dahil"),
    ("saat 09:30'da", "saat dokuz otuzda"),
    ("Anthropic'in modeli", "antropikin modeli"),
    ("1.499,90 TL", "bin dört yüz doksan dokuz virgül doksan te le"),
    ("Q1 bütçesi", "Q1 bütçesi"),
]


def test_sayi():
    for n, b in SAYI:
        assert sayi(n) == b, (n, sayi(n))


def test_sira():
    for n, b in SIRA:
        assert sira(n) == b, (n, sira(n))


def test_ek():
    for g, e, b in EK:
        assert ek_bagla(g, e) == b, (g, e, ek_bagla(g, e))


def test_metin():
    for m, b in METIN:
        assert okut(m) == b, (m, okut(m))


def test_sozluk_bicimi():
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "okunus.csv")
    with open(yol, encoding="utf-8") as f:
        satirlar = list(csv.DictReader(f))
    yazimlar = [r["yazim"] for r in satirlar]
    assert len(yazimlar) == len(set(yazimlar)), "aynı yazım iki kez var"
    for r in satirlar:
        assert r["yazim"].strip() and r["okunus"].strip() and r["kategori"].strip(), r
        assert r["okunus"] == r["okunus"].strip(), r


if __name__ == "__main__":
    hata = 0
    for ad, f in list(globals().items()):
        if ad.startswith("test_"):
            try:
                f()
                print("✓", ad)
            except AssertionError as e:
                hata += 1
                print("✗", ad, e)
    raise SystemExit(1 if hata else 0)
