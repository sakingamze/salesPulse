# SalesPulse - Veri Tabanlı Satış Analiz ve Karar Sistemi

Bu proje, şehir, ürün ve fiyat segmenti bazlı satış verilerini analiz ederek işletmeler için veri tabanlı kararlar üreten bir sistemdir.

## Proje Amacı

Satış verilerini analiz ederek:
- kârlılığı artırmaya yönelik içgörüler üretmek
- stok risklerini tespit etmek
- kampanya performansını değerlendirmek
- segment bazlı satış davranışlarını anlamak

## Özellikler

- Veri temizleme ve hazırlama
- Satış ve kârlılık analizi
- Kampanya etkisi analizi
- Fiyat segmenti karşılaştırması (Ekonomik, Orta, Premium)
- Stok riski tespiti
- Otomatik içgörü üretimi
- Aksiyon önerileri
- Grafik çıktıları

## Üretilen Analizler

- Kampanyalı ve kampanyasız satış performansı karşılaştırması
- Segment bazlı satış ve kârlılık analizi
- Yüksek satış ancak düşük kâr getiren ürünlerin tespiti
- Stok riski olan ürünlerin belirlenmesi
- Otomatik oluşturulan iş içgörüleri ve öneriler

## Proje Yapısı

salesPulse/
├── data/               # Satış verisi (CSV)
├── output/             # Grafik ve rapor çıktıları
├── src/
│   ├── analysis.py
│   ├── data_loader.py
│   ├── decision_engine.py
│   ├── visualization.py
│   └── report.py
└── main.py

## Nasıl Çalıştırılır

pip install pandas matplotlib
python main.py

## Kullanılan Teknolojiler

- Python
- Pandas
- Matplotlib

## Örnek İçgörüler

- Kampanyalı ürünler daha yüksek satış ortalaması üretmektedir
- Premium segment düşük satış hacmine rağmen yüksek kârlılık sağlamaktadır
- Ekonomik segment yüksek satış hacmi üretmekte ancak marj düşüktür
- Belirli ürünlerde stok riski oluşmaktadır
