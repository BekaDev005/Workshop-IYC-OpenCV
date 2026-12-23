# 14. Ders: HSV Renk Maskesi + Morfoloji (`_14_Ders.py`)

## 1. Dosyanın Amacı
Canlı kamera/video görüntüsünü **HSV** renk uzayına dönüştürerek Trackbar (kaydırıcı) yardımıyla renk maskeleme yapar, kırmızı renk sarmalını (`H alt > H ust`) iki aralık birleştirerek çözer ve morfoloji açık/kapalı farkını canlı gösterir.

## 2. Çalışma Notu
Canlı kamera/video akışı ve OpenCV Trackbar penceresi gerektirdiği için kullanım ve panel yapısı aşağıda özetlenmiştir.

## 3. Etkileşimli Kontroller
| Tuş / Araç | İşlev |
| :--- | :--- |
| `p` | Ekran ortasındaki 60×60 kutunun ortalama HSV rengini öğren ve kaydırıcıları güncelle |
| `m` | Morfolojik temizlemeyi (`OPEN` + `CLOSE`) aç/kapa |
| Trackbarlar | `H alt/ust` (0–179), `S alt/ust` (0–255), `V alt/ust` (0–255), `Cekirdek` (1–21) |
| `q` | Çıkış |

## 4. Beklenen Görsel Çıktı Yapısı (2×2 Grid)
1. **KAMERA:** Ortada hedef kutusu ve aktif HSV alt/üst sınırları.
2. **HAM MASKE (`inRange`):** Morfoloji öncesi parça ve delik sayıları.
3. **MORFOLOJİ:** Açık/kapalı durumu, çekirdek boyutu ve temizlenmiş parça/delik sayıları.
4. **SONUÇ:** `cv2.bitwise_and` ile maskenin orijinal görüntüye uygulanmış hali.
