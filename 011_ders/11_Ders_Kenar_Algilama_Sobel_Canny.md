# 11. Ders: Kenar Algılama — Sobel ve Canny (`_11_ders.py`)

## 1. Dosyanın Amacı
`cv2.Canny` öncesinde neden **Gaussian Blur** yapılması gerektiğini, **Sobel X / Sobel Y** yönlü türevlerinin farkını ve Canny alt/üst eşik değerlerinin kenar sayısına etkisini gösterir.

## 2. Temel Çıkarımlar
- `cv2.Canny` kendi içinde bulanıklaştırma **yapmaz**. Bulanıklaştırmadan uygulandığında gürültü pikselleri de kenar sanılır.
- **Sobel X** dikey kenarları, **Sobel Y** yatay kenarları yakalar; büyüklük $\sqrt{S_x^2 + S_y^2}$ tüm yönleri birleştirir.
- Pratik eşik kuralı: `alt_esik ≈ ust_esik / 2`.

## 3. Terminal Çıktısı
```text
================================================================
 BULANIKLAŞTIRMANIN ETKİSİ
================================================================
  Bulanıklaştırmadan  :  11,693 kenar pikseli
  Bulanıklaştırdıktan :   2,002 kenar pikseli

================================================================
 CANNY EŞİK DEĞERLERİ
================================================================
  ( 20,  60)  ->   8,766 kenar pikseli
  ( 50, 150)  ->   2,341 kenar pikseli
  (100, 200)  ->   2,002 kenar pikseli
  (180, 300)  ->   1,621 kenar pikseli
```

## 4. Görsel Çıktılar
### 1. Bulanıklaştırmanın Etkisi
![Bulanik Etkisi](gorseller/11_ders_bulanik_etkisi.png)

### 2. Sobel Yönlü Türev
![Sobel](gorseller/11_ders_sobel.png)

### 3. Canny Eşik Değerleri Karşılaştırması
![Canny Esik](gorseller/11_ders_canny_esik.png)
