# Gün 55 — Zaman Çizelgesinde Artık Kısıt İncelemesi

## Kavram

Bir sıralama kenarını kaldırmak, başka yol varsa dolaylı sıralamayı ortadan kaldırmaz. Orijinal delili değiştirmeden erişilebilirliği incele. Alternatif yollar otomatik olarak bağımsız kaynak değildir.

## Çözümlü örnek

a→b, b→c, a→c: a→c çıkarılınca b üzerinden sıra korunur. Sadece a→c varsa korunmaz.

## Yerel uygulama

1. [Uygulama kodunu](lab.py) oku; örneğin sonucunu tahmin et.
2. Bu klasörde çalıştır:

```sh
python -m unittest -v test_lab.py
```

3. [Regresyon testlerini](test_lab.py) incele ve her sınır durumunu belirle.
4. Bir sentetik girdiyi değiştir; beklenen ve gözlenen sonucu karşılaştır.

## Mini görev

Kenarlara kaynak kimliği ekle; erişilebilirliği bağımsız doğrulamadan ayır.

## Tekrar soruları

- Sonuç hangi varsayımlara dayanıyor?
- Hangi sınır durumu kararı değiştirir?
- Bu model gerçek bir sistem hakkında neyi kanıtlamaz?

Sadece sentetik yerel veriler kullan; dış servis gerekmez.

[🇬🇧 English](notes.md)
