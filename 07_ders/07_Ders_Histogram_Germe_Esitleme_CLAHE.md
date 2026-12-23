# 7. Ders: Histogram Germe, Eşitleme ve CLAHE (`_7_Ders.py`)

## 1. Dosyanın Amacı
Düşük kontrastlı veya dengesiz aydınlatılmış görüntülerde kontrast artırma yöntemlerini (**Germe**, **Global Eşitleme**, **CLAHE**) ve renkli görüntülerde doğru/yanlış histogram eşitleme yaklaşımlarını karşılaştırır.

## 2. Temel Fonksiyonlar ve Mantığı
- `germe(gri)`: `cv2.normalize(..., 0, 255, cv2.NORM_MINMAX)` ile piksel aralığını 0-255 arasına doğrusal olarak yayar.
- `esitleme(gri)`: `cv2.equalizeHist(gri)` ile global histogram eşitleme yapar.
- `clahe_uygula(gri, limit=2.5, kare=(8, 8))`: **Contrast Limited Adaptive Histogram Equalization** uygular; görüntüyü 8×8 bloklara bölüp yerel kontrastı dengeler.
- `renkli_yanlis_yol(bgr)` vs `renkli_clahe(bgr)`: BGR kanallarını ayrı ayrı eşitlemek renkleri bozar. Doğru yol, görüntüyü **LAB** uzayına çevirip yalnızca **L (parlaklık)** kanalına CLAHE uygulamaktır.
- `lokal_kontrast(gri, pencere=15)`: Yerel pencere içinde standart sapma ortalamasını alarak detay görünürlüğünü ölçer.

## 3. Terminal Çıktısı
```text
==================================================================
 DENEY A : DÜZGÜN IŞIK, DÜŞÜK KONTRAST
==================================================================
  1. ORIJINAL  ->  ortalama= 135.7   global std= 21.2   yerel kontrast=  1.8
  2. GERME     ->  ortalama= 135.9   global std= 80.9   yerel kontrast=  7.0
  3. ESITLEME  ->  ortalama= 122.9   global std= 81.0   yerel kontrast=  7.5
  4. CLAHE     ->  ortalama= 141.2   global std= 22.9   yerel kontrast=  2.7
==================================================================
 DENEY B : DENGESİZ IŞIK + GÜNEŞ YANSIMASI
==================================================================
  1. ORIJINAL  ->  ortalama=  99.2   global std= 53.1   yerel kontrast=  7.7
  2. GERME     ->  ortalama=  92.2   global std= 55.6   yerel kontrast=  8.0
  3. ESITLEME  ->  ortalama= 128.3   global std= 73.6   yerel kontrast=  9.6
  4. CLAHE     ->  ortalama= 109.2   global std= 48.7   yerel kontrast= 12.6
```

## 4. Görsel Çıktılar
### Deney A: Düzgün Işık, Düşük Kontrast
<img width="1024" height="400" alt="7_ders_deney_b" src="https://github.com/user-attachments/assets/27d0331f-8220-41cb-802e-25bd9f68a04e" />
<img width="1024" height="400" alt="7_ders_deney_a" src="https://github.com/user-attachments/assets/c62d3eb6-fab5-40d3-be2b-89899e39b291" />
<img width="960" height="240" alt="7_ders_renkli" src="https://github.com/user-attachments/assets/4e0c5c9f-de7d-418e-b34d-b8325f7c818c" />
