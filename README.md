---
license: cc-by-4.0
language:
- tr
pretty_name: Türkçe Okunuş Sözlüğü (Bar Evreni)
task_categories:
- text-to-speech
tags:
- turkish
- tts
- pronunciation
- text-normalization
- g2p
size_categories:
- 1K<n<10K
configs:
- config_name: default
  data_files: okunus.csv
---

# Türkçe Okunuş Sözlüğü

Türkçe metin okuma (TTS) sistemlerinin sık takıldığı yabancı marka adları, yapay zekâ terimleri, kısaltmalar, birimler ve yer adları için **Türkçe söyleniş** tablosu. Yanında metni tek satırla okunuşa çeviren küçük bir araç (`okut.py`) vardır.

Türkçe sesler "ChatGPT"yi harf harf, "Google"ı İngilizce yazımıyla, "%59"u yanlış sırayla okuyabiliyor. "13.12.2026"yı, "14:05"i, "Mehmet'e"yi de çoğu zaman yanlış okuyor. Bu tablo ve araç, metni sese göndermeden önce düzeltmek için hazırlandı. Ekrandaki yazı ve altyazı değişmez; yalnız sese giden metin değişir.

**1704 satır, 19 kategori.**

> **Ana geliştirme bu depoda.** Güncellemeler, yeni satırlar ve araç geliştirmeleri burada yapılır. Yanlış bir okunuş gördüyseniz ya da satır eklemek istiyorsanız [katkı rehberine](KATKI.md) bakın; Issue ve Pull Request'leriniz memnuniyetle karşılanır. [Hugging Face'teki kopya](https://huggingface.co/datasets/barevreni/turkce-okunus-sozlugu) buradan ara sıra yeni sürüm olarak yenilenir.

**Hemen deneyin:** [tarayıcıda deneme sayfası](https://huggingface.co/spaces/barevreni/turkce-okunus-sozlugu) · [GitHub'daki kopyası](https://bar-ailesi.github.io/turkce-okunus-sozlugu/). Metni yapıştırın, okunuşunu görün ve tarayıcının Türkçe sesiyle ham metinle karşılaştırarak dinleyin.

## Hızlı kullanım

```python
from okut import okut

okut("ChatGPT'ye 13.12.2026 saat 14:05'te sordum, %59 indirimle 1.250 TL ödedim.")
# "çet ci pi tiye on üç aralık iki bin yirmi altı saat on dört sıfır beşte sordum,
#  yüzde elli dokuz indirimle bin iki yüz elli te le ödedim."
```

```bash
python okut.py "Mehmet'e 21. yüzyılın 3. çeyreğinde 25°C'de 5 km yürüdüğünü söyle."
# mehmede yirmi birinci yüzyılın üçüncü çeyreğinde yirmi beş santigrat derecede beş kilometre yürüdüğünü söyle.
```

JavaScript (tarayıcı ya da Node), aynı kurallarla:

```js
const okuyucu = TurkceOkunus.okuyucuKur(okunusCsvMetni);   // <script src="okut.js">
okuyucu.okut("Saat 14:05'te Zoom'da buluşalım.");          // "Saat on dört sıfır beşte zumda buluşalım."
```

`okut.py` ve `okut.js` şunları yapar (ek kütüphane gerekmez):

- Sözlükteki her satırı uygular: uzun kalıplar önce, sözcük sınırlarına dikkat ederek ("ChatGPT" önce, "GPT" sonra).
- Tek harfli birimleri (`m`, `g`, `L`, `W`…) yalnız bir sayıdan hemen sonra geldiğinde değiştirir; "m harfi" olduğu gibi kalır.
- Sayıları Türkçe yazıya çevirir: `1.250` → bin iki yüz elli, `3,5` → üç virgül beş, `-3` → eksi üç.
- Yüzde ve binde sayıdan önce okunur: `%59` → yüzde elli dokuz.
- Para sembolü sayıdan sonra okunur: `$5` → beş dolar, `€49,90` → kırk dokuz virgül doksan avro.
- Tarih ve saat: `13.12.2026` → on üç aralık iki bin yirmi altı, `09:30` → dokuz otuz, `20:00` → yirmi.
- Sıra sayısı: `21. yüzyıl` → yirmi birinci yüzyıl (noktadan sonra küçük harfle devam ediyorsa).
- Kesme işaretli ekler: sözlükte olmayan özel adlarda okurken yumuşama kuralı uygulanır (**Mehmet'e → mehmede, Zonguldak'a → zonguldağa**; tek heceli adlar yumuşamaz: Türk'e → türke). Sayılarda da: `4'e` → dörde, `2026'da` → iki bin yirmi altıda.

## Sütunlar

| Sütun | Açıklama |
|---|---|
| `yazim` | Metinde geçtiği hali (büyük/küçük harfe duyarlı) |
| `okunus` | Türkçe sese verilecek söyleniş |
| `kategori` | Aşağıdaki tabloya bakın |
| `not` | Gerekirse kullanım notu. "yalnız sayıdan sonra" yazan satırlar tek başına değiştirilmemelidir. |

## Kategoriler

| Kategori | İçerik | Satır |
|---|---|---|
| `yapay_zeka` | Yapay zekâ | 78 |
| `teknoloji_marka` | Teknoloji markaları ve yazılım | 138 |
| `sosyal_medya` | Sosyal medya | 68 |
| `uygulama_hizmet` | Uygulamalar ve hizmetler | 46 |
| `e_ticaret_kargo` | E-ticaret, ödeme, kargo | 67 |
| `kisaltma_tr` | Türkçe kısaltmalar ve unvanlar | 142 |
| `kisaltma_yabanci` | Yabancı kısaltmalar | 157 |
| `birim` | Birimler ve semboller | 80 |
| `uzay` | Uzay | 71 |
| `otomotiv` | Otomotiv | 59 |
| `moda_marka` | Moda ve kozmetik | 60 |
| `yiyecek_gunluk` | Yiyecek ve içecek | 84 |
| `spor` | Spor | 47 |
| `oyun` | Oyunlar | 61 |
| `finans_kripto` | Finans ve kripto | 60 |
| `is_ingilizcesi` | İş ve günlük İngilizce | 156 |
| `yer_adi` | Yabancı yer adları | 96 |
| `saglik_bilim` | Sağlık, bilim, ünlü adlar | 125 |
| `kesme_eki` | Kesme işaretli ekler | 109 |

## Kendi uygulamanızda kullanırken

- Uzun kalıpları önce uygulayın ("ChatGPT" → önce, "GPT" → sonra).
- Büyük/küçük harfe duyarlı eşleştirin: "OK" değişir, Türkçe "ok" değişmez.
- `not` sütununda "yalnız sayıdan sonra" yazan birimleri yalnız bir sayıdan hemen sonra değiştirin.
- **Kesme işaretli özel ad + ek:** Türkçe seslerin çoğu kesme işaretini görünce eki ayrı okur ("Aralık'ı" → "aralık-ı"). Doğrusu, yazıda yumuşamayan son ünsüzün okurken yumuşamasıdır (p→b, ç→c, t→d, k→ğ; "nk" → "ng"). `kesme_eki` kategorisindeki satırlar örnektir; `okut.py` bu kuralı sözlükte olmayan adlara da uygular.

## Kaynak ve sınırlar

İlk satırlar, Bar Evreni'nin Türkçe bilgilendirme videolarında [yazgı-tts](https://huggingface.co/erkamk/yazgi-tts-1) ile denenip kulakla kontrol edilen okunuşlardan derlendi. Sonraki satırlar günlük Türkçe kullanımdaki yaygın söylenişlerden derlendi ve tek tek gözden geçirildi. Bazı adların birden fazla yaygın söylenişi vardır; burada en yaygın olduğunu düşündüğümüz biri verildi. Türkçede başka anlamı olan kısa yazımlar (ör. "ok", "fan", "EV", "UN") bilerek sözlüğe alınmadı. Öneri ve düzeltmeler için Community sekmesini kullanabilirsiniz.

## Dosyalar

| Dosya | İş |
|---|---|
| `okunus.csv` | Sözlük |
| `okut.py` | Metni okunuşa çeviren araç (`okut`, `sayi`, `sira`, `ek_bagla`) |
| `okut.js` | Aynı araç, tarayıcı/Node için; 1.687 örnekte Python sürümüyle birebir aynı sonucu verir |
| `index.html` | Tarayıcıda deneme sayfası |
| `test_okut.py` | Testler (`python -m pytest -q`) |

## Sürümler

- **2.1** (23 Aralık 2026): 72 yeni satır. Bar'ın merak defterinde en sık geçen yabancı bilim terimleri, ünlü adlar, kurumlar ve kısaltmalar (Noam Chomsky, Lynn Margulis, LIGO, ARPANET, TCP, Velociraptor, New York Times gibi).
- **2.0** (Aralık 2026): 165 satırdan 1632 satıra çıktı; otomotiv, moda, spor, oyun, finans, uygulamalar, yer adları, iş İngilizcesi gibi yeni kategoriler eklendi. `okut.py` ve `okut.js` araçları, testler ve tarayıcıda deneme sayfası eklendi.
- **1.0** (Kasım 2026): İlk sürüm, 165 satır.

## Lisans

Veri: CC BY 4.0. Kullanırken "Bar Evreni — Türkçe Okunuş Sözlüğü" diye kaynak göstermeniz yeterli. `okut.py`, `okut.js`, `index.html` ve testler: Apache-2.0.

Hazırlayan: **[Bar Evreni](https://huggingface.co/barevreni)** · insanlara yardım için geliştirilen Türkçe yapay zekâ · [@bar.evreni](https://www.instagram.com/bar.evreni/)

Diğer araçlar: [Türkçe Gizli Komut Dedektörü](https://huggingface.co/spaces/barevreni/turkce-gizli-komut-dedektoru) · [Merak Reel](https://huggingface.co/spaces/barevreni/merak-reel) · [Afet Durum Kartı](https://huggingface.co/spaces/barevreni/afet-durum-karti) · [Odug: çocuklar için bilim](https://bar-ailesi.github.io/odug/)

Bar Ailesi'nin bütün araçları: **[bar-ailesi.github.io](https://bar-ailesi.github.io/)**
