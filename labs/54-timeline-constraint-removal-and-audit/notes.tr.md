# Gün 54 — Zaman Çizelgesi Kısıt Çıkarma ve Denetim

## Temel kavram

Tartışmalı kenarı çıkarırken orijinal delili koru. Öncesi ve sonrası erişilebilirliği karşılaştır. Çift yönlü erişim eşzamanlılık değil tutarsızlıktır.

## Çözümlü örnek

A→B (e1), B→C (e2), C→A (e3): conflict; e3 hariç tutulursa A, C'den önce gelir.

## Yerel uygulama

```sh
python timeline.py
python -m unittest -v test_lab.py
```

[Uygulama](timeline.py) ve [regresyon testlerini](test_lab.py) incele. Çalıştırmadan önce negatif ve sınır durumlarının sonucunu tahmin et.

## Mini görev

C→A için ikinci kenar ekle; yalnızca e3'ü çıkarmanın çelişkiyi çözmediğini göster.

## Sınırlamalar

Yalnızca sentetik verileri kullan. Varsayımları ve bilinmeyen sonuçları ayrı kaydet; bu model üretim kontrolü değildir.
