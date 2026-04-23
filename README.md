# SalesPulse - Veri Tabanlı Satış Analiz ve Karar Sistemi

SalesPulse, satış verilerini analiz ederek işletmeler için veri odaklı kararlar üreten bir sistemdir. Proje; kârlılık analizi, stok riski tespiti, kampanya değerlendirmesi ve otomatik içgörü üretimi yaparak karar destek mekanizması sağlar.

## Proje Amacı

Bu proje, satış verilerini işleyerek:
- kârlılığı artırmaya yönelik aksiyonlar önermek
- stok risklerini erken tespit etmek
- kampanya performansını analiz etmek
- fiyat segmentlerine göre müşteri davranışını anlamak

amacıyla geliştirilmiştir.

## Özellikler

- Veri yükleme ve temizleme
- Satış ve kârlılık analizi
- Kampanya etkisi analizi
- Fiyat segmenti bazlı karşılaştırma
- Stok riski tespiti
- Otomatik içgörü üretimi
- Aksiyon öneri sistemi
- Streamlit dashboard görselleştirmesi

## Üretilen Analizler

- Kampanyalı ve kampanyasız satış karşılaştırması
- Segment bazlı satış ve kârlılık analizi
- Yüksek satış ancak düşük kâr getiren ürünlerin tespiti
- Stok riski taşıyan ürünlerin belirlenmesi
- Bölgesel satış ve kâr dağılımı
- Otomatik oluşturulan iş içgörüleri

## Proje Yapısı

salesPulse/
├── data/
├── output/
├── src/
│   ├── analysis.py
│   ├── data_loader.py
│   ├── decision_engine.py
│   ├── visualization.py
│   └── report.py
├── app.py
├── main.py
├── .gitignore
└── README.md

## Nasıl Çalıştırılır

pip install pandas matplotlib streamlit  
python main.py  
python -m streamlit run app.py

## Kullanılan Teknolojiler

- Python
- Pandas
- Matplotlib
- Streamlit

## Örnek İçgörüler

- Kampanyalı ürünler daha yüksek satış ortalamasına sahiptir  
- Premium segment düşük hacimde satış yapmasına rağmen yüksek kârlılık sağlar  
- Ekonomik segment yüksek satış hacmi üretir ancak marj düşüktür  
- Bazı ürünlerde stok riski oluşmaktadır ve müdahale gerektirir  

## Sonuç

SalesPulse, satış verilerini sadece analiz etmekle kalmaz, aynı zamanda anlamlı içgörüler ve uygulanabilir aksiyonlar üreterek karar süreçlerini destekler.
