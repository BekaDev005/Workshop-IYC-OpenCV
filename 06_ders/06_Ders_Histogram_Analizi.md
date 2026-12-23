# 6. Ders: Histogram Analizi ve Teşhisi (`_6_Ders.py`)

## 1. Dosyanın Amacı
Gri seviye görüntülerin piksel parlaklık dağılımlarını (histogramlarını) çıkarır ve görüntünün **ortalama parlaklık (`mean`)** ile **standart sapma (`std` - kontrast)** değerlerine bakarak otomatik teşhis koyar.

## 2. Temel Fonksiyonlar ve Mantığı
- `histogram_ciz(gri, ...)`: `cv2.calcHist` ile 256 bin'lik histogram hesaplar, `cv2.normalize` ile tuvale sığdırıp çizer.
- `histogram_yorumla(gri)`:
  - Ortalama `< 70` ise: **KARANLIK - az pozlanmis**
  - Ortalama `> 185` ise: **PARLAK - yanmis olabilir**
  - Standart sapma `< 40` ise: **DUSUK KONTRAST - puslu**
  - Aksi halde: **IYI POZLANMIS**
- `ornek_uret(tip)`: `cv2.convertScaleAbs(temel, alpha, beta)` ile sentetik olarak karanlık, parlak, düşük kontrastlı ve normal test görüntüleri üretir.

## 3. Terminal Çıktısı
```text
==============================================================
 HİSTOGRAM TEŞHİSİ
==============================================================
  karanlik         ->  ortalama=  47.4  std= 24.9   KARANLIK - az pozlanmis
  dusuk_kontrast   ->  ortalama= 135.7  std= 21.2   DUSUK KONTRAST - puslu
  normal           ->  ortalama= 135.6  std= 71.0   IYI POZLANMIS
  parlak           ->  ortalama= 207.2  std= 34.6   PARLAK - yanmis olabilir
```

## 4. Görsel Çıktı
Üst sırada test görüntüleri, alt sırada ise her birine ait histogram ve otomatik teşhis metni yer alır:
<img width="1024" height="400" alt="6_ders_histogram" src="https://github.com/user-attachments/assets/4da05c2a-96e1-4420-a995-ca62a31e6782" />

