Markdown
# Geliştirme Ortamı Kurulumu ve Kütüphane Doğrulama (OpenCV Setup)

Bu betik, Python tabanlı bilgisayarlı görü (Computer Vision) projeleri öncesinde gerekli kütüphanelerin doğru kurulduğunu ve sürümlerinin uyumlu olduğunu doğrulamak amacıyla hazırlanmıştır.

## 🎯 Projenin Amacı
* Sistemdeki aktif Python, OpenCV, NumPy, Matplotlib ve Pillow (PIL) sürümlerini kontrol etmek.
* Sıfırdan siyah bir matris (tuval) oluşturarak temel çizim fonksiyonlarının (`cv2.circle`, `cv2.putText`) ve pencere yönetiminin (`cv2.imshow`) sorunsuz çalıştığını test etmek.

## 🛠️ Kullanılan Teknolojiler
* **Python 3.x**
* **OpenCV (`opencv-python`)**
* **NumPy**
* **Matplotlib & Pillow (PIL)**

## 🚀 Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install opencv-python numpy matplotlib pillow
