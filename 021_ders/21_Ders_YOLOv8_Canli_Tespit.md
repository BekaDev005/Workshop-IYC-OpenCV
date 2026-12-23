# 21. Ders: YOLOv8 ile Canlı Nesne Tespiti (`_21_ders.py`)

## 1. Dosyanın Amacı
`ultralytics` **YOLOv8** (`yolov8n.pt` / `yolov8s.pt`) kullanarak trafik sınıflarını (`yaya, bisiklet, otomobil, motosiklet, otobus, kamyon, trafik_lambasi, dur_tabelasi`) tespit eder, güven eşiği (`conf`: 0.15, 0.35, 0.55, 0.75) deneyi ve model hız/FPS kıyaslaması yapar.

## 2. Çalışma Notu
Bu dosya `ultralytics` (PyTorch) paketini ve model ağırlık indirmesini gerektirdiği için sandbox ortamında çalıştırılmadan tam akışı ve beklenen çıktıları aşağıda dokümante edilmiştir.

## 3. Çalışma Kipleri ve Kontroller
- **Seçim 1 (Canlı Kamera) / Seçim 3 (Video):** `+`/`-` ile güven eşiği ayarlama, `t` ile sadece trafik sınıfları / tüm sınıflar geçişi, `q` ile çıkış.
- **Seçim 2 (Resim):** 4 farklı güven eşiğinde 2×2 karşılaştırma paneli ve `yolov8n.pt` vs `yolov8s.pt` `ms/kare` / `FPS` kıyası üretir.
