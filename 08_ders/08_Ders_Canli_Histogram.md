# 8. Ders: Canlı Kamera / Video Histogram Analizi (`_8_Ders.py`)

## 1. Dosyanın Amacı
Web kamerasından (veya kamera açılamazsa `veri/video/ornek.mp4` yedek videosundan) canlı görüntü alarak anlık histogram ve kontrast iyileştirme yöntemlerini etkileşimli olarak test eder.

## 2. Çalışma Notu
Bu dosya **canlı kamera/video akışı** (`cv2.VideoCapture(0)`) ve klavye etkileşimi gerektirdiği için sunucu/sandbox ortamında doğrudan canlı pencere açılmadan dokümante edilmiştir.

## 3. Etkileşimli Kontroller
| Tuş | İşlev |
| :--- | :--- |
| `o` | Orijinal gri görüntü |
| `g` | Histogram Germe (`cv2.normalize`) |
| `e` | Global Histogram Eşitleme (`cv2.equalizeHist`) |
| `c` | CLAHE (`clipLimit=2.5, tileGridSize=(8,8)`) |
| `q` | Çıkış |

## 4. Beklenen Görsel Çıktı Yapısı
- **Sol Panel (480×360):** İşlenmiş gri görüntü, üstte aktif `KIP` ve teşhis (`histogram_yorumla`), altta `ort` ve `kontrast (std)` değerleri.
- **Sağ Panel (360×360):** O kareye ait canlı histogram grafiği (`_6_Ders.histogram_ciz`).
