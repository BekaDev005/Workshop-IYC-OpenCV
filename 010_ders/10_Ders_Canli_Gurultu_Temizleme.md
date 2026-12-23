# 10. Ders: Canlı Gürültü Temizleme ve Bilateral Filtre (`_10_ders.py`)

## 1. Dosyanın Amacı
Canlı kamera veya video akışı üzerinde 4 farklı yumuşatma filtresini (**Ortalama, Gauss, Medyan, Bilateral**) FPS ve **Laplacian keskinlik ölçümü** ile karşılaştırır; ayrıca filtrenin görüntüden neyi sildiğini (`absdiff`) 3. bir panelde görselleştirir.

## 2. Çalışma Notu
Canlı kamera/video kaynağı (`cv2.VideoCapture(0)`) gerektirdiği için etkileşimli çalışma yapısı ve beklenen ekran düzeni aşağıda özetlenmiştir.

## 3. Etkileşimli Kontroller
| Tuş | İşlev |
| :--- | :--- |
| `1` | Filtre yok (Orijinal) |
| `2` | Ortalama (`cv2.blur`) |
| `3` | Gauss (`cv2.GaussianBlur`) |
| `4` | Medyan (`cv2.medianBlur`) |
| `5` | Bilateral (Kenar koruyan filtre) |
| `+` / `-` | Çekirdek boyutunu (`k`) 3 ile 31 arasında tek sayı olarak artır/azalt |
| `q` | Çıkış |

## 4. Beklenen Görsel Çıktı Yapısı (3 Yan Yana Panel)
1. **ORIJINAL:** Ham kamera karesi ve Laplacian keskinlik değeri.
2. **TEMİZLENMİŞ:** Seçili filtre (`k` boyutu), anlık FPS ve filtre sonrası keskinlik değeri.
3. **FİLTRENİN SİLDİĞİ:** `cv2.absdiff(kare, temiz) * 6` görüntüsü. Bu panelde nesne kenarları belirgin görünüyorsa filtre detay kaybına yol açıyor demektir.
