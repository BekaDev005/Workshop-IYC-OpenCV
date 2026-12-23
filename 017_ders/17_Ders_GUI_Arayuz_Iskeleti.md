# 17. Ders: CustomTkinter Görüntü İşleme Arayüz İskeleti (`_17_Ders.py`)

## 1. Dosyanın Amacı
`customtkinter` ve `PIL` kullanarak **video/kamera oynatma, canlı parlaklık/kontrast ayarları, güven eşiği kaydırıcısı, fare ile poligon ROI (şerit) çizimi, ekran görüntüsü alma ve MP4 video kaydı** yapabilen masaüstü kontrol paneli iskeleti sunar.

## 2. Çalışma Notu
Bu dosya masaüstü **GUI penceresi** (`customtkinter`) ve etkileşimli video/kamera akışı gerektirdiği için sunucu ortamında pencere açılmadan mimarisi dokümante edilmiştir.

## 3. Arayüz Bölümleri ve Özellikler
- **Sol Kontrol Paneli (300 px):**
  - Video yükleme / kamera başlatma / oynat-duraklat
  - Güven skoru (eşik %0–100) slider'ı
  - Fare ile sol (yeşil) ve sağ (kırmızı) şerit poligonu çizme ve temizleme
  - Parlaklık (-100…+100), kontrast (0.50…2.50) ve kare geçiş süresi (1–120 ms) slider'ları
  - Canlı analiz raporu metin kutusu, ilerleme çubuğu, ekran görüntüsü ve video kayıt butonları
- **Sağ İzleme Tuvali:** İşlenmiş görüntüyü oran koruyarak (`aspect ratio`) gösterir; alt barda kare numarası, çözünürlük ve FPS bilgisini verir.
