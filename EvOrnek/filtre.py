import cv2

kamera = cv2.VideoCapture(0) 

while True:
   ret, kare = kamera.read()
   if not ret : break


   # STEP 2: Araya giriyoruz : Goruntuyu griye cevirme 

   gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)

   # STEP 2: Puruzleri Utule (5,5 degeri bulaniklik siddetidir, tek sayi olmalidir)

   bulanik = cv2.GaussianBlur(gri, (5,5), 0)

   # 3 Canny algoritması ile kenarları bul (Alt ve üst eşik değerleri: 50 ve 150)

   kenarlar = cv2.Canny(bulanik, 50, 150)

   # 4 Değiştirilmiş görüntüyü ekrana bas

   cv2.imshow("Karakalem Filtresi", kenarlar)

   # Normal renkli halini de yan yana görmek istersen şu satırı da ekleyebilirsin:
   # cv2.imshow("Orjinal", kare)

   if cv2.waitKey(1) & 0xFF == ord('q'):
      break

kamera.release()
cv2.destroyAllWindows()
