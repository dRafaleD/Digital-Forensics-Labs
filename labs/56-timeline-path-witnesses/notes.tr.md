# Gün 56 — Zaman Çizelgesinde Kanıt Yolları

## Kavram

Sıralama raporu yalnızca erişilebilirliği değil iddiayı destekleyen kısıtları da göstermelidir. Genişlik öncelikli arama, kaynak etiketli en kısa yollardan birini döndürür. Yol, verilen grafikteki çıkarımı gösterir; kısıtların doğru veya bağımsız olduğunu kanıtlamaz. Ters yöndeki çelişkili yollar ayrıca incelenmelidir.

## Çözümlü örnek

s1 kaynağından a→b, s2 kaynağından b→c: a→c kanıt yolu iki kenar içerir. s3 doğrudan kenarı varsa kısa yol sadece s3 içerir.

## Yerel uygulama

Önce [lab.py](lab.py) dosyasını oku ve sonuçları tahmin et.

```sh
python -m unittest -v test_lab.py
```

Testlerde normal, sınır ve ret durumlarını karşılaştır. [test_lab.py](test_lab.py)

## Mini görev

Kasıtlı çelişkili sentetik grafikte iki yönü de test et. Birini gerçek kabul etmek yerine iki kanıt yolunu raporda sakla.

## Tekrar

- Hangi varsayımlar gerekli?
- Hangi sınır durumu sonucu değiştiriyor?
- Sonuç neyi kanıtlamıyor?

Yalnızca zararsız yerel örnekler kullan.

[English](notes.md)
