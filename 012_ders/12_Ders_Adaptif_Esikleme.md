# 12. Ders: Sabit, Otsu ve Adaptif Eşikleme (`_12_ders.py`)

## 1. Dosyanın Amacı
Dengesiz aydınlatılmış (örneğin yandan ışık vurmuş yazılı kağıt) bir sahnede **Sabit Eşik**, **Otsu (Otomatik Global Eşik)** ve **Adaptif Eşikleme (Gaussian / Mean)** yöntemlerini 2×2 canlı panelde karşılaştırır.

## 2. Çalışma Notu
Canlı kamera/video kaynağı (`cv2.VideoCapture(0)`) gerektirdiği için kontroller ve beklenen panel yapısı aşağıda dokümante edilmiştir.

## 3. Etkileşimli Kontroller
| Tuş | İşlev |
| :--- | :--- |
| `w` / `s` | Sabit eşik değerini ±5 değiştir |
| `e` / `d` | Adaptif blok boyutunu ±2 değiştir (3–101 arası tek sayı) |
| `r` / `f` | Sabit `C` değerini ±1 değiştir (-20–50) |
| `m` | Adaptif yöntemi `GAUSSIAN_C` ↔ `MEAN_C` olarak değiştir |
| `q` | Çıkış |

## 4. Beklenen Görsel Çıktı Yapısı (2×2 Grid)
- **Sol Üst:** Orijinal kamera görüntüsü
- **Sağ Üst:** Sabit Eşikleme (`esik` değeri yazılı)
- **Sol Alt:** Otsu Otomatik Eşikleme (hesaplanan optimal eşik değeri yazılı)
- **Sağ Alt:** Adaptif Eşikleme (yöntem, blok boyutu ve `C` değeri yazılı)
