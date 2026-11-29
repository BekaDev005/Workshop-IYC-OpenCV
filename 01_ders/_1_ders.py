import cv2 
import numpy as np 


YOL =  ""
# resim\images.jpg

gorsel = cv2.imread(YOL) 

if gorsel is None:
   print("Gorsel Dosyasi Bos Geldi, Lutfen Ayarlamalari Yapin")
   gorsel = np.zeros((300, 400, 3), dtype=np.uint8)
   cv2.rectangle(gorsel, (50, 50),(350, 250), (0, 165, 255), -1)
   cv2.circle(gorsel, (200, 150), 60, (0, 255, 0))


#resim kuniesini elde etme 

yukseklik, genislik, kanal = gorsel.shape


print("Gorsel Boyutlari", gorsel.shape)
print("Gorsel Yukseklik", yukseklik)
print("Gorsel Genisligi", genislik)
print("Gorsel Kanal", kanal)

cv2.imshow("1.gorsel", gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows() 

