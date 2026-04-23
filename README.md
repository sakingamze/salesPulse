# SalesPulse - Bölgesel Satış Karar Sistemi

Bu proje, şehir ve ürün bazlı satış verilerini analiz ederek işletmeler için karar önerileri üretir.

## Özellikler

- Satış ve kâr analizi
- Ürün performans değerlendirme
- Otomatik karar üretimi
- Metin tabanlı rapor oluşturma

## Kullanılan Teknolojiler

- Python
- pandas

## Proje Yapısı

salesPulse/
│
├── data/
│   └── sales.csv
├── output/
│   └── report.txt
├── src/
│   ├── analysis.py
│   ├── data_loader.py
│   ├── decision_engine.py
│   └── report.py
├── main.py
└── README.md

## Nasıl Çalıştırılır

pip install pandas
python main.py

## Örnek Çıktı

- Ankara - Telefon: Yüksek kâr → stok artır
- İstanbul - Laptop: Düşük satış → kampanya yap

## Amaç

Bu sistem, satış verilerini analiz ederek işletmelere:

- hangi ürünü öne çıkarması gerektiğini
- hangi üründe kampanya yapması gerektiğini
- hangi ürünün stokunun artırılması gerektiğini

belirlemekte yardımcı olur.