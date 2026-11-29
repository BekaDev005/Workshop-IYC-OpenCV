import os
import cv2

# Берём путь к папке, где лежит сам скрипт yuz_takip.py
script_dir = os.path.dirname(os.path.abspath(__file__))
xml_path = os.path.join(script_dir, 'haarcascade_frontalface_default.xml')

yuz_bulucu = cv2.CascadeClassifier(xml_path)

if yuz_bulucu.empty():
    raise IOError(f"XML dosyasi yuklenemedi: {xml_path}")

kamera = cv2.VideoCapture(0)

while True:
    ret, kare = kamera.read()
    if not ret:
        break

    gri_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
    yuzler = yuz_bulucu.detectMultiScale(gri_kare, scaleFactor=1.3, minNeighbors=5)

    for (x, y, genislik, yukseklik) in yuzler:
        cv2.rectangle(kare, (x, y), (x + genislik, y + yukseklik), (0, 255, 0), 3)
        cv2.putText(kare, "Insan", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Guvenlik kamerasi - Yuz Tespiti", kare)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

kamera.release()
cv2.destroyAllWindows()

