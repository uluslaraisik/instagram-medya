# Antalya Uluslara Işık Kilisesi — Instagram medya

Instagram gönderileri için otomatik yayınlanan görsel ve videolar.

## Yayın nasıl çalışır
Site yalnızca önümüzdeki 4-6 haftanın dosyalarını yayınlar (GitHub Pages sınırı 1 GB). Bütün dosyalar depoda kalır.
- `YYYY-MM-DD/` klasörleri kendi haftasından yaklaşık 4 hafta önce kendiliğinden açılır.
- Diğer dosyaların tarihi `.yayin/tarihler.json` içindedir. Tarih değişirse orayı da güncelleyin. Listede olmayan dosya her zaman yayınlanır.
- Seçim her itmede ve pazartesi/perşembe günleri yeniden yapılır (`.github/workflows/yayin.yml`).
