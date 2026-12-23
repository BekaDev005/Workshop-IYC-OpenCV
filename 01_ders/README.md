<img width="800" height="600" alt="d01_goruntu_anatomisi" src="https://github.com/user-attachments/assets/d035e220-009f-401b-bcbe-3a10a5f72e42" />
---

`_1_ders.py` için `README.md`

# Temel Görüntü Okuma, Fallback Tuval Oluşturma ve Boyut Analizi

Bu uygulama, diskten bir görüntü dosyasının okunmasını, dosya bulunamadığında programın çökmesini önleyen yedek (fallback)
bir test görseli üretilmesini ve görüntünün temel matris özelliklerinin incelenmesini kapsar.

## 🎯 Neler Öğrenildi ve Uygulandı?
 **Hata Yönetimi (Fallback):** `cv2.imread()` ile okunan dosya `None` dönerse, NumPy kullanarak 300x400 boyutlarında yapay 
 bir görüntü oluşturulur ve üzerine geometrik şekiller çizilir.
 
 **Matris Künyesi Çıkarma:** `.shape` özelliği kullanılarak görüntünün yükseklik, genişlik ve renk kanalı (BGR) değerleri ayrıştırılır.
 
 **Pencere Yaşam Döngüsü:** `cv2.imshow()`, `cv2.waitKey(0)` ve `cv2.destroyAllWindows()` ile bellek sızıntısı olmadan pencere kapatma işlemi uygulanır.

## 🚀 Çalıştırma
bash
python _1_ders.py
