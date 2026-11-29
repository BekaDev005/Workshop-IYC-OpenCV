import cv2

# step 1 Bilgisayra bagli ilk kamerayi (0, index) yakala 

kamera = cv2.VideoCapture(0)

# sektor kurali : Donanimher zaman duzgun calismayabilir, kontrol et  

if not kamera.isOpened(): 
   print("Hata: Kamera bulunamadi veya baska bir uygulama tarafindan kullaniyor.") 
   exit()

print("Kamera basariyla acildi! Cikmak icin 'q' tusuna basin.")

# step 2 Sonsuz dongu ile surekli fotograft cek 

while True:
   # ret: Goruntu basariyla alindi mi(True/False)
   # kare: O anki fotograft matrisi

   ret, kare = kamera.read() 

   if not ret: 
      print("Hata: Kameradan kare okunamadi. Baglanti kopmus olabilir.")
      break


   # step 3: Çektiğimiz anlık fotoğrafı (kareyi) ekranda göster

   cv2.imshow("Benim Ilk OpenCV Pencerem", kare)

   # Adım 4: Klavyeyi dinle ve programı kapatma şartı ekle
    # waitKey(1) -> Pencereleri yenilemek için OpenCV'ye 1 milisaniye süre verir
    # Eğer klavyeden 'q' tuşuna basılırsa döngüyü kırar
    
   if cv2.waitKey(1) & 0xFF == ord('q'): 
      break

# Adım 5: Temizlik (Çok önemlidir!)
# Kamerayı serbest bırakmazsan, ışığı açık kalır ve Teams/Zoom gibi uygulamalar kameranı kullanamaz.

kamera.release()
cv2.destroyAllWindows()
