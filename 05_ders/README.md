### `_5_Ders.py` için `README.md`

```markdown
# Gerçek Zamanlı Canny Kenar Tespiti ve Video Kayıt Sistemi

Canlı kamera veya video kaynağından alınan görüntülere gerçek zamanlı kenar tespiti filtresi uygulayan ve işlenen akışı `.mp4` formatında diske kaydeden video işleme uygulamasıdır.

## 🎯 İşlem Hattı (Processing Pipeline)
1. **Gri Tonlama ve Gürültü Azaltma:** Her kare `BGR2GRAY` ile tek kanala düşürülür ve `5x5` Gaussian Blur ile yumuşatılır.
2. **Kenar Tespiti:** `cv2.Canny(gri, 80, 160)` algoritması ile nesne sınırları çıkarılır ve yeşil renk kanalına atanarak orijinal görüntüyle harmanlanır.
3. **Video Yazma (`VideoWriter`):** `mp4v` kodeği kullanılarak belirlenen FPS ve çözünürlükte `ciktilar/islenmis_video.mp4` dosyasına kayıt yapılır.
4. **Canlı Durum Takibi:** Ekranda `REC` göstergesi ve terminalde anlık ilerleme çubuğu (progress bar) sunulur.

## ⌨️ Kontroller
* **`q` tuşu:** 10 saniyelik hedef süre dolmadan kaydı güvenli şekilde sonlandırır ve dosyayı kaydeder.

## 🚀 Çalıştırma
```bash
python _5_Ders.py
