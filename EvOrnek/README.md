Markdown# 👁️ OpenCV ve MediaPipe ile Bilgisayarla Görme (Computer Vision) Uygulamaları

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Tasks_API-orange?style=for-the-badge)

Bu depo, Python kullanarak **Bilgisayarla Görme (Computer Vision)** ve gerçek zamanlı görüntü işleme temellerini öğrenme,
test etme ve pekiştirme sürecimde geliştirdiğim modüler uygulamaları içermektedir. Proje kapsamında düşük seviyeli piksel 
manipülasyonlarından modern derin öğrenme tabanlı el eklem noktası (landmark) tespitine kadar uzanan temel pratikler yer almaktadır.

---

## 🗂️ Dizin Yapısı

Model dosyalarının (`.xml` ve `.task`) betikler tarafından sorunsuz bulunabilmesi için proje kök dizin yapısı aşağıdaki şekilde düzenlenmiştir:

```text
├── cameraPractice.py                  # Temel kamera akışı ve pencere yönetimi
├── filtre.py                          # Renk uzayı dönüşümleri ve gerçek zamanlı filtreler
├── hareket.py                         # Kare farkı (Frame Differencing) tabanlı hareket algılama
├── yuz_takip.py                       # Haar Cascade ile gerçek zamanlı yüz tespiti
├── finger_counter.py                  # MediaPipe ile el eklem tespiti ve parmak sayma
├── haarcascade_frontalface_default.xml # OpenCV ön eğitimli yüz tanıma modeli
├── hand_landmarker.task               # MediaPipe el eklem tespiti görev modeli
└── README.md                          # Proje dokümantasyonu

🔍 Uygulamaların Teknik Detayları

1. cameraPractice.py — Temel Video Akışı ve I/O YönetimiNe Yapar? Web kamerasından
canlı görüntü yakalar ve gerçek zamanlı bir pencere döngüsü içinde ekrana yansıtır.
Çalışma Mantığı: cv2.VideoCapture(0) ile donanım bağlantısı kurar. Sonsuz while döngüsü içinde her bir kareyi (frame) okur,
ayna görüntüsü veya boyutlandırmagibi temel işlemleri uygular.
Çıkış / Kontrol: Kullanıcı çıkış tuşuna (q veya ESC) bastığında cap.release() ve cv2.destroyAllWindows()
çağrılarak bellek ve kamera kaynağı güvenli biçimde serbest bırakılır.

2. filtre.py — Görüntü İşleme ve Renk Uzayı DönüşümleriNe Yapar? Ham kamera görüntüsüne gerçek zamanlı görsel filtreler ve
renk uzayı dönüşümleri uygular.
Çalışma Mantığı: OpenCV'nin varsayılan BGR renk formatını Grayscale (Gri Tonlama) veya HSV
gibi uzaylara dönüştürür; gürültü azaltma (Gaussian/Median Blur) veya kenar tespiti gibi temel konvolüsyon filtrelerini canlı akış üzerinde görselleştirir.

3. hareket.py — Gerçek Zamanlı Hareket Algılama (Motion Detection)Ne Yapar? Sabit bir kamera açısında
sahneye giren veya hareket eden nesneleri algılar.
Çalışma Mantığı:Ardışık iki kare ($t$ ve $t-1$) arasındaki mutlak piksel farkını
(cv2.absdiff) hesaplar.Işık değişimlerinden kaynaklanan mikro gürültüleri elemek için gri tonlama, bulanıklaştırma ve ikili eşikleme
(cv2.threshold) uygular.Tespit edilen beyaz bölgelerin konturlarını (cv2.findContours) bularak belirli bir alan eşiğinin üzerindeki
hareketleri işaretler.

4. yuz_takip.py — Klasik Nesne Tespiti ile Yüz TakibiNe Yapar? Kamera kadrajındaki insan yüzlerini gerçek zamanlı
olarak tespit eder ve sınırlayıcı kutu (bounding box) içine alır.
Çalışma Mantığı: Dizin içindeki haarcascade_frontalface_default.xml
sınıflandırıcısını yükler. İşlem maliyetini düşürmek için kareleri gri tonlamaya çevirir ve detectMultiScale algoritması ile farklı
ölçeklerdeki yüzleri tarayarak koordinatlarını (x, y, w, h) ekrana çizer.

5. finger_counter.py — Derin Öğrenme Tabanlı Parmak SayacıNe Yapar? Kamera karşısındaki elin açık parmak sayısını gerçek zamanlı
hesaplar ve ekrana yazdırır.
Çalışma Mantığı:MediaPipe Tasks API (hand_landmarker.task) kullanarak el üzerindeki 21 adet 3B eklem
noktasını (landmark) çıkarır.İşaret, orta, yüzük ve serçe parmaklar için uç nokta (tip) ile alt eklem noktasının (PIP) Y-ekseni
koordinatlarını karşılaştırır.Başparmak için yatay eksen (X-ekseni) açıklığını ve görüntü aynalama (flip) durumunu hesaba katarak
açık parmak sayısını dinamik olarak toplar.

🛠️ Teknoloji YığınıDil:
Python 3.10 – 3.12 (MediaPipe uyumluluğu için önerilen sürüm aralığı)
Görüntü İşleme: opencv-python
Yapay Zeka / El Takibi: mediapipe
Veri ve Matris İşlemleri: numpy


Bağımlılıkları yükleyin:
Bash pip install opencv-python mediapipe numpy
Uygulamaları çalıştırın:Bash python finger_counter.py

🧩 Karşılaşılan Teknik Zorluklar ve ÇözümlerGeliştirme sürecinde karşılaşılan ve çözüme kavuşturulan başlıca teknik noktalar:
Dosya Yolu (Path) Bağımlılığı: .xml ve .task uzantılı model dosyalarının farklı çalışma dizinlerinden çalıştırıldığında bulunamaması sorunu,
dosya yollarının betik konumuna (os.path.abspath(__file__)) göre dinamik çözümlenmesiyle giderildi.
Ayna Görüntüsü (Flip) ve Koordinat İnversiyonu:
Kullanıcı deneyimini iyileştirmek için kamera görüntüsü yatayda çevrildiğinde (cv2.flip), başparmak açıklık kontrolündeki sağ/sol yön mantığı koordinat
sistemine uygun olarak yeniden kalibre edildi.Gürültü ve FPS Dengesi: Hareket algılama ve yüz tespitinde işlem yükünü azaltmak adına kareler işlenmeden
önce gri tonlamaya dönüştürülerek gerçek zamanlı akıcılık (FPS) korundu.
