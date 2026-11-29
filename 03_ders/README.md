---

###  `_3_Ders.py` için `README.md`

```markdown
# Geometrik Dönüşümler: ROI, Gaussian Blur, Döndürme ve Dijital Zoom

Görüntü işleme boru hatlarında (pipeline) sıkça kullanılan bölgesel odaklanma ve uzamsal dönüşüm
 tekniklerini 2x2'lik bir karşılaştırma panelinde sunan uygulamadır.

## 🎯 Uygulanan Teknikler
1. **ROI (Region of Interest):** NumPy dilimleme (slicing) yöntemiyle görüntü üzerinde belirli bir koordinat
 aralığı seçilir ve işaretlenir.
2. **Bölgesel Bulanıklaştırma:** Seçilen ROI alanına `(51, 51)` çekirdek boyutunda `cv2.GaussianBlur`
 uygulanarak arka plan korunurken hedef alan sansürlenir/yumuşatılır.
3. **Afin Dönüşümü (Döndürme):** `cv2.getRotationMatrix2D` ve `cv2.warpAffine` kullanılarak görüntü merkez etrafında
30 derece döndürülür.
4. **Dijital Zoom:** Merkezden kırpma ve `INTER_LINEAR` enterpolasyonu ile 2x yakınlaştırma fonksiyonu uygulanır.

## 🚀 Çalıştırma
```bash
python _3_Ders.py
