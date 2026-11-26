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
size_categories:
- n<1K
configs:
- config_name: default
  data_files: okunus.csv
---

# Türkçe Okunuş Sözlüğü

Türkçe metin okuma (TTS) sistemlerinin sık takıldığı yabancı marka adları, yapay zekâ terimleri, kısaltmalar ve birimler için **Türkçe söyleniş** tablosu.

Türkçe sesler "ChatGPT"yi harf harf, "Google"ı İngilizce yazımıyla, "%59"u yanlış sırayla okuyabiliyor. Bu tablo, metni sese göndermeden önce düzeltmek için hazırlandı. Ekrandaki yazı ve altyazı değişmez; yalnız sese giden metin değişir.

## Sütunlar

| Sütun | Açıklama |
|---|---|
| `yazim` | Metinde geçtiği hali |
| `okunus` | Türkçe sese verilecek söyleniş |
| `kategori` | kesme_eki, yapay_zeka, teknoloji_marka, sosyal_medya, e_ticaret_kargo, kisaltma_tr, kisaltma_yabanci, birim, uzay, yiyecek_gunluk |
| `not` | Gerekirse kullanım notu |

## Kullanım önerisi

- Uzun kalıpları önce uygulayın ("ChatGPT" → önce, "GPT" → sonra).
- Tek harfli birimleri (`m`, `g`) yalnız bir sayıdan hemen sonra geldiğinde değiştirin.
- `%` Türkçede sayıdan önce okunur: `%59` → "yüzde elli dokuz".
- **Kesme işaretli özel ad + ek:** Türkçe seslerin çoğu kesme işaretini görünce eki ayrı okur ("Aralık'ı" → "aralık-ı"). Doğrusu, yazıda yumuşamayan son ünsüzün okurken yumuşamasıdır: **Aralık'ı → aralığı, Zonguldak'a → zonguldağa, Mehmet'e → mehmede**. Sese giden metinde kesme işaretini kaldırıp yumuşamış hali yazın (p→b, ç→c, t→d, k→ğ; "nk" → "ng"). Tek heceli adlarda yumuşama olmaz (Türk'e → türke). `kesme_eki` kategorisindeki satırlar örnektir.

## Kaynak ve sınırlar

Tablo, Bar Evreni'nin Türkçe bilgilendirme videolarında [yazgı-tts](https://huggingface.co/erkamk/yazgi-tts-1) ile denenip kulakla kontrol edilen okunuşlardan ve günlük Türkçe kullanımdan derlendi. Bazı adların birden fazla yaygın söylenişi vardır; burada en yaygın olduğunu düşündüğümüz biri verildi. Öneri ve düzeltmeler için Community sekmesini kullanabilirsiniz.

## Lisans

CC BY 4.0. Kullanırken "Bar Evreni — Türkçe Okunuş Sözlüğü" diye kaynak göstermeniz yeterli.

Hazırlayan: **Bar Evreni** · insanlara yardım için geliştirilen Türkçe yapay zekâ · [@bar.evreni](https://www.instagram.com/bar.evreni/)
