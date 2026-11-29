import  cv2

kamera = cv2.VideoCapture(0)

referens_kare = None 

print("Kamera aciliyor... Lutfen ilk 2 saniyede kameraninonunde hareket etmeyin, arka plani ezberliyor.")


while True: 
   ret, kare = kamera.read()
   if not ret: break 

   durum  = "Guvenli" #VArsayilan durumumuz 

   # 1. İşlem gücü ve temizlik için standart hazırlık
   gri = cv2.cvtColor(kare, cv2.COLOR_BGRA2GRAY)

   # Hareketi bulurken ufak ışık titreşimleri bizi yanıltmasın diye "ağır" bir bulanıklaştırma yapıyoruz (21x21)

   bulanik = cv2.GaussianBlur(gri,(21,21), 0) 

   # 2. Referans kare (boş oda) henüz alınmadıysa, ilk gördüğünü referans kabul et ve döngüye baştan başla
   if referens_kare is None: 
      referens_kare = bulanik 
      continue 

   # 3. MATEMATİK ZAMANI: Boş oda ile şu anki görüntü arasındaki farkı bul 

   fark =cv2.absdiff(referens_kare, bulanik)

   # 4. EŞİKLEME (Thresholding): Farklılık 25 değerinden büyükse orayı bembeyaz (255) yap, küçükse simsiyah (0) yap.
    # Böylece elimizde sadece hareket eden nesnenin bembeyaz bir silüeti kalır.

   _, esiklenmis = cv2.threshold(fark, 25,255, cv2.THRESH_BINARY) 

   # Silüetteki delikleri kapatmak ve şekli belirginleştirmek için genişletme (dilate) yapıyoruz

   esiklenmis = cv2.dilate(esiklenmis, None, iterations=2)

   # 5. SINIRLARI BUL: Bembeyaz olan o hareketli silüetin dış hatlarını (konturlarını) tespit et
   konturlar, _ = cv2.findContours(esiklenmis, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

   for kontur in konturlar:
      # Sektör Sırrı: Eğer hareket eden şey çok küçükse (örneğin kameranın önünden geçen bir sinek), bunu görmezden gel.
      if cv2.contourArea(kontur) < 5000: # 5000 pikselden küçük alanları yoksay
         continue



      # Eğer buraya geldiyse, büyük bir hareket var demektir!
      durum = "Tehlike! Hareket Var"

      # Hareketi kutu içine al 

      (x, y, genislik, yukseklik) = cv2.boundingRect(kontur)
      cv2.rectangle(kare, (x, y), (x +genislik, y+yukseklik),(0, 0,255), 3)


   # 6. Ekrana durumu yazdır
   renk = (0, 0, 255) if durum !="Guvenli" else (0,255, 0)
   cv2.putText(kare, durum, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, renk, 3)


   # Görüntüleri ekrana bas (Nasıl çalıştığını anlamak için fark matrisini de ekranda gösteriyoruz)

   cv2.imshow("Guvenli kamerasi", kare)
   cv2.imshow("Arka Plan Farki (Bilgisayarin Gordugu", esiklenmis)

   if cv2.waitKey(1) & 0xFF == ord('q'):
      break


kamera.release()
cv2.destroyAllWindows()