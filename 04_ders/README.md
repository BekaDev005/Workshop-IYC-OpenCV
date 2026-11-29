---

### `_4_Ders.py` için `README.md`

```markdown
# Görüntü Aritmetiği ve Etkileşimli Canlı Filigran (Watermark) Uygulaması

Bu proje, görüntü işlemede piksel taşması (overflow) problemini kanıtlayan bir demo ile canlı kamera akışı üzerine dinamik filigran ve parlaklık kontrolü ekleyen etkileşimli bir araçtan oluşur.

## 🎯 Öne Çıkan Kavramlar
* **Doygunluk (Saturation) vs. Taşma (Modulo):** Standart NumPy toplama işleminde (`250 + 20 = 14`) oluşan taşma hatası ile OpenCV'nin `cv2.add()` (`250 + 20 = 255`) doygunluk mantığı konsolda karşılaştırılır.
* **Alfa Harmanlama (Alpha Blending):** `cv2.addWeighted()` kullanılarak dinamik olarak üretilen filigran katmanı canlı görüntü üzerine şeffaf biçimde bindirilir.
* **Otomatik Kaynak Yedekleme:** Kamera bulunamazsa `veri/video/ornek.mp4` dosyasını döngüsel olarak oynatır.

## ⌨️ Klavye Kontrolleri
| Tuş | İşlev |
| :--- | :--- |
| **`+` / `-`** | Filigran saydamlığını artırır / azaltır |
| **`w` / `s`** | Görüntü parlaklığını artırır / azaltır (`cv2.add` / `cv2.subtract`) |
| **`k`** | O anki kareyi `ciktilar/` klasörüne `.jpg` olarak kaydeder |
| **`q`** | Uygulamadan çıkış yapar |

## 🚀 Çalıştırma
bash
python _4_Ders.py
