# Gün 53 — Delil Grafiğinde Geçişli Çelişki İncelemesi

## Öğrenme hedefi

A, B'den; B, C'den önce ise A, C'den öncedir. Ters kenar döngü oluşturur; kaynağı sakla ve zorla tam sıralama üretme.

## Çözümlü örnek

A→B→C ve C→A katı zaman sırasıyla çelişir; bağımsız D için sıra çıkarılamaz.

## Yerel uygulama

`graph_review.py` dosyasındaki sentetik örnekleri çalıştır. Önce sonucu tahmin et, ardından assertion sonuçlarıyla karşılaştır. Gerçek sistem, ağ bağlantısı veya kimlik bilgisi gerekmez.

## Tekrar soruları

1. Olumlu bir sonuca varmadan önce hangi değişmez koşul doğrulanmalı?
2. Örnekteki sınır durumunun sonucu nedir?
3. Bu model hangi sonuçları desteklemez?

## Mini görev

Uygun olduğu ölçüde boş girdi, tam sınır ve çelişkili girdi için birer örnek ekle. Çalıştırmadan önce beklenen sonucu yaz.

## Sınırlamalar

Bu bir eğitim modelidir; üretim güvenlik kontrolü değildir. Bilinmeyen sonuçları doğrulanmış negatiflerden ayır.
