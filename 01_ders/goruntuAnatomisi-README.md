---

###  `d01_01_goruntuAnatomisi.py` için `README.md`

```markdown
# Dijital Görüntünün Anatomisi: Piksel, Matris ve BGR Kanalları

Bilgisayarların bir görüntüyü nasıl sayısal bir matris olarak yorumladığını
uygulamalı olarak gösteren analiz betiğidir.

## 🎯 Özellikler ve Teknik Detaylar
* **Matris & Bellek Analizi:** Görüntünün veri tipi (`uint8`),
toplam piksel sayısı ve bellekte kapladığı boyut (KB) hesaplanır.
* **Piksel Seviyesinde Erişim:** NumPy'ın `[y, x]` (satır, sütun) indeksleme mantığı kullanılarak görüntünün
tam merkezindeki pikselin B, G, R değerleri okunur.
* **Kanal Ayrıştırma ve Görselleştirme:** `cv2.split()` ve `cv2.merge()`
fonksiyonları ile Mavi, Yeşil ve Kırmızı kanallar ayrı ayrı izole edilir.
* **4'lü Panel Sunumu:** `np.hstack` ve `np.vstack` kullanılarak orijinal
görüntü ile üç renk kanalı tek bir karşılaştırma ekranında birleştirilir.

## 🚀 Çalıştırma
```bash
python d01_01_goruntuAnatomisi.py

<img width="800" height="600" alt="d01_goruntu_anatomisi" src="https://github.com/user-attachments/assets/bf1a90ec-d719-4109-9cc5-5b6dd362d2a8" />

