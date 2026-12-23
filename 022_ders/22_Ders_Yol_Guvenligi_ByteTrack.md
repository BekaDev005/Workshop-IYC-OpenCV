# 22. Ders: Gerçek Zamanlı Yol Güvenliği ve ByteTrack (`_22_ders.py`)

## 1. Dosyanın Amacı
**YOLOv8 + ByteTrack (`model.track`)** ile araç sınıflarını (`otomobil, motosiklet, otobus, kamyon`) takip eder, sol/sağ şerit poligonlarında **anlık ve toplam benzersiz araç sayımı**, **yoğunluk etiketi (`AKICI` / `ORTA` / `YOGUN`)**, **kare atlama (`kare_atlama`) optimizasyonu** ve **`ciktilar/trafik_analizi.json`** raporu üretir.

## 2. Çalışma Notu
Bu dosya `ultralytics`, `lap` paketlerini ve `veri/video/trafik.mp4` (veya canlı kamera) kaynağını gerektirdiği için çalıştırılmadan mimarisi ve kontrolleri dokümante edilmiştir.

## 3. Etkileşimli Kontroller
| Tuş | İşlev |
| :--- | :--- |
| `a` / `z` | Kare atlama değerini 1–10 arasında artır/azalt (FPS etkisini canlı gözlemleme) |
| `+` / `-` | Güven eşiğini (`conf`) ±0.05 değiştir |
| `q` | Çıkış ve JSON analiz raporunun kaydedilmesi |
