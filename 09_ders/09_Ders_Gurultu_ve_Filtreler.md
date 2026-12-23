# 9. Ders: Gürültü Türleri ve Filtre Karşılaştırması (`_9_Ders.py`)

## 1. Dosyanın Amacı
Görüntülere yapay olarak **Gaussian gürültüsü** (sensör kumlanması) ve **Tuz-Biber gürültüsü** (bozuk siyah/beyaz piksel) ekleyip **Ortalama (`blur`)**, **Gauss (`GaussianBlur`)** ve **Medyan (`medianBlur`)** filtrelerini **PSNR (dB)** metriğiyle yarıştırır.

## 2. Temel Sonuçlar
- **Gaussian Gürültüde:** Gauss ve Medyan filtreleri birbirine çok yakın PSNR puanları verir; Gauss daha doğal görünüm sunarken Medyan dokuyu hafif düzleştirir.
- **Tuz-Biber Gürültüsünde:** **Medyan filtre açık ara kazanır.** Ortalama ve Gauss filtreleri siyah/beyaz noktaları komşularına yayarak gri lekelere dönüştürür.

## 3. Terminal Çıktısı
```text
==================================================================
 DENEY 1 : GAUSSIAN GÜRÜLTÜ (sensör kumlanması)
==================================================================
  Kirli      PSNR = 19.39 dB
  Ortalama   PSNR = 26.63 dB
  Gauss      PSNR = 27.45 dB
  Medyan     PSNR = 27.88 dB

[i] Kazanan: Medyan.  Gauss-Medyan farkı: 0.43 dB

==================================================================
 DENEY 2 : TUZ-BİBER GÜRÜLTÜSÜ (bozuk piksel)
==================================================================
  Kirli      PSNR = 18.29 dB
  Ortalama   PSNR = 26.17 dB
  Gauss      PSNR = 26.69 dB
  Medyan     PSNR = 29.95 dB

[i] Kazanan: Medyan.
```

## 4. Görsel Çıktılar
### Deney 1: Gaussian Gürültü
<img width="1360" height="260" alt="9_ders_gaussian" src="https://github.com/user-attachments/assets/4ef04534-7119-4620-b3cc-d8558b008e4c" />


### Deney 2: Tuz-Biber Gürültüsü
<img width="1360" height="260" alt="9_ders_tuz_biber" src="https://github.com/user-attachments/assets/fbe18a33-91fb-4a5e-a5b5-937ec1ed0056" />

