---

###  `_2_ders.py` için `README.md`

```markdown
# Modüler Görüntü Okuma ve Gerçek Zamanlı Kamera Akışı

Fonksiyonel programlama yapısıyla (`resim_alma` ve `kamera_alma`) hem statik görselleri analiz eden hem de
web kamerasından canlı görüntü yakalayan OpenCV uygulamasıdır.

## 🎯 Özellikler
* **Modüler Yapı:** Statik dosya işlemleri ve canlı kamera akışı ayrı fonksiyonlar altında izole edilmiştir.
* **Canlı Video Yakalama:** `cv2.VideoCapture(0)` ile varsayılan kameradan kare (frame) okuma döngüsü kurulmuştur.
* **Gerçek Zamanlı Ön İşleme:** Kameradan gelen her kare `400x300` çözünürlüğe ölçeklenir (`cv2.resize`)
 ve ayna efekti için yatay eksende çevrilir (`cv2.flip`).

## ⌨️ Kontroller
* **`q` tuşu:** Canlı kamera akışını sonlandırır ve pencereleri kapatır.

## 🚀 Çalıştırma
```bash
python _2_ders.py
