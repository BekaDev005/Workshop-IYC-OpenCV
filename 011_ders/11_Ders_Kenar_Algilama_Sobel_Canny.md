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
<img width="1600" height="300" alt="11_ders_bulanik_etkisi" src="https://github.com/user-attachments/assets/ec9960d4-d9cd-41c2-aef8-2e1a00ae5fc0" />


### 2. Sobel Yönlü Türev
<img width="1600" height="300" alt="11_ders_sobel" src="https://github.com/user-attachments/assets/dea8999d-8430-4683-b7b3-1933385b4e7f" />


### 3. Canny Eşik Değerleri Karşılaştırması
<img width="1600" height="300" alt="11_ders_canny_esik" src="https://github.com/user-attachments/assets/0c15e39e-0a0a-4b37-886f-abcc18c26143" />

