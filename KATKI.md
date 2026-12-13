# Katkı rehberi

Türkçe Okunuş Sözlüğü'nün ana evi bu depodur. Güncellemeler, yeni satırlar ve araç geliştirmeleri burada yapılır; Hugging Face'teki kopya ara sıra buradan yeni sürüm olarak yenilenir.

## Nasıl katkı verebilirsiniz?

- **Yanlış okunuş mu gördünüz?** Bir Issue açın: yazımı, bizdeki okunuşu ve doğrusunu yazın.
- **Yeni satır mı eklemek istiyorsunuz?** `okunus.csv` dosyasına ekleyip bir Pull Request gönderin.
- **Araçta hata mı buldunuz?** Hatalı çıktıyı veren metni Issue'ya ekleyin.

## Satır eklerken

- Biçim: `yazim,okunus,kategori,not`. Kategoriler README'deki tablodadır.
- Okunuşu Türkçe harflerle, günlük konuşmadaki en yaygın söylenişle yazın; belirsiz sesler için `ı` kullanın ("Google" → `gugıl`).
- Türkçede başka anlamı olan kısa yazımları eklemeyin ("ok", "fan", "EV", "UN" gibi); metni bozarlar.
- Yalnız bir sayıdan sonra anlam taşıyan birimler için `not` sütununa `yalnız sayıdan sonra` yazın.
- Kişisel bilgi (gerçek kişilerin adresi, telefonu vb.) eklemeyin; ünlü ve kamuya açık adların söylenişi olabilir.

## Göndermeden önce

```bash
python -m pytest -q        # ya da: python test_okut.py
```

Testler geçmeli. `okut.py`'de bir kural değiştirdiyseniz aynı değişikliği `okut.js`'ye de yapın; iki sürüm aynı sonucu vermelidir.

## Lisans

Gönderdiğiniz sözlük satırları CC BY 4.0, kod değişiklikleri Apache-2.0 ile yayımlanır.

Hazırlayan: Bar Evreni · insanlara yardım için geliştirilen Türkçe yapay zekâ
