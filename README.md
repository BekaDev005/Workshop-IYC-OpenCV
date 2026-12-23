# Workshop-IYC-OpenCV — Öğrenme Yolculuğu ve Bilgisayarla Görme Portfolyosu

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Matris_%C4%B0%C5%9Flemleri-013243?style=for-the-badge&logo=numpy&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple?style=for-the-badge)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Tasks_API-orange?style=for-the-badge)

Bu depo, **IYC OpenCV Workshop** sürecinde sıfırdan başlayarak gerçek zamanlı **Bilgisayarla Görme (Computer Vision)** uygulamaları geliştirme yolunda edindiğim pratik deneyimleri, öğrendiğim temel algoritmaları ve pekiştirme amaçlı geliştirdiğim kendi projelerimi (`EvOrnek`) içermektedir.

Workshop boyunca görüntülerin arka planda aslında nasıl birer sayısal matris olduğunu kavradım ve pikselleri manipüle etmekten histogram/morfoloji analizine, çoklu nesne takibine, otonom karar destek sistemlerine ve **YOLOv8 + ByteTrack** tabanlı derin öğrenme uygulamalarına uzanan kapsamlı bir temel oluşturdum.

---

## 🎯 Kazanılan Yetenekler ve Teknik Beceriler (Skills)

Bu eğitim ve uygulama süreci sonunda aşağıdaki yetkinlikleri kazandım:

* **Görüntü Matrisi ve Veri Yapısı Hakimiyeti:** Görüntülerin 3 boyutlu NumPy dizileri (Yükseklik, Genişlik, BGR Kanalları) olarak nasıl temsil edildiğini öğrendim; piksel bazlı okuma, yazma ve dilimleme (slicing) işlemlerini uygulayabiliyorum.
* **Gerçek Zamanlı Video İşleme Pipeline'ı Kurma:** Web kamerasından (`cv2.VideoCapture`) veya video dosyalarından canlı akış almayı, kare hızını (FPS) koruyarak gerçek zamanlı filtreler uygulamayı ve işlenen çıktıyı `cv2.VideoWriter` ile diske kaydetmeyi öğrendim.
* **Savunmacı Programlama ve Hata Yönetimi (Fallback):** Dosya yolu hataları veya kamera bağlantı sorunlarında uygulamanın çökmesini önlemek için NumPy ile yedek (fallback) test tuvalleri oluşturmayı ve dinamik dosya yolu (`os.path`) çözümlemeyi deneyimledim.
* **Uzamsal Dönüşümler ve Piksel Aritmetiği:** Afin dönüşümleri (döndürme, ölçekleme), bölgesel odaklanma (ROI) ve taşma (overflow) hatalarını önleyen doygunluk tabanlı piksel aritmetiği (`cv2.add`, `cv2.addWeighted`) ile dinamik filigran ekleme mantığını kavradım.
* **Histogram Analizi ve Kontrast İyileştirme:** Histogram çıkarma, otomatik pozlama teşhisi, doğrusal germe, global eşitleme ve renkli görüntülerde renk bozulmasını önleyen **LAB + CLAHE** yöntemlerini uyguladım.
* **Gürültü Temizleme ve Kenar/Eşikleme Teknikleri:** Gaussian ve tuz-biber gürültülerini PSNR ile kıyaslayarak Ortalama, Gauss, Medyan ve kenar koruyan Bilateral filtreleri; Sobel yönlü türev, Canny kenar tespiti, Otsu ve Adaptif eşiklemeyi kullandım.
* **Morfolojik İşlemler ve Renk Maskeleme:** HSV uzayında kırmızı sarmal çözümü dahil Trackbar tabanlı dinamik maskeleme ile Aşınma, Genişleme, Açma ve Kapama reçetelerini uygulayarak maske temizliği yaptım.
* **Nesne Takibi, Geometrik Kalibrasyon ve Karar Destek:** Kontur/alan filtresi, Öklid mesafesi tabanlı `MerkezIzleyici` ile ID takibi, çizgi sayacı, MOG2 arka plan çıkarma, pinhole kamera modeliyle hız/mesafe tahmini ve yasak bölge (`pointPolygonTest`) ihlal alarmları geliştirdim.
* **Modern Derin Öğrenme ve Arayüz Geliştirme:** **Haar Cascade** ve **MediaPipe Tasks API**'ye ek olarak **YOLOv8** ile canlı nesne tespiti, **ByteTrack** ile çoklu araç takibi ve **`customtkinter`** ile fare destekli masaüstü görüntü işleme arayüzü oluşturdum.

---

## 📂 Proje Yapısı

```text
Workshop-IYC-OpenCV/
├── 01_ders/                # Görüntü okuma, matris künyesi ve fallback tuval üretimi
├── 02_ders/                # Fonksiyonel yapı ve gerçek zamanlı kamera akışı
├── 03_ders/                # ROI seçimi, Gaussian Blur, döndürme ve dijital zoom
├── 04_ders/                # Piksel taşması (overflow) analizi ve etkileşimli filigran
├── 05_ders/                # Canny kenar tespiti ve gerçek zamanlı video kayıt sistemi
├── 06_ders/                # Histogram analizi ve otomatik pozlama teşhisi
├── 07_ders/                # Histogram germe, eşitleme ve LAB + CLAHE
├── 08_ders/                # Canlı kamera/video histogram analizi
├── 09_ders/                # Gürültü türleri (Gaussian/Tuz-Biber) ve PSNR filtre yarışı
├── 10_ders/                # Canlı gürültü temizleme, Bilateral filtre ve absdiff
├── 11_ders/                # Kenar algılama: Sobel yönlü türev ve Canny eşik analizi
├── 12_ders/                # Sabit, Otsu ve Adaptif eşikleme (Gaussian/Mean)
├── 13_ders/                # Morfolojik işlemler (aşınma, genişleme, açma, kapama)
├── 14_ders/                # HSV renk maskesi, Trackbar kontrolleri ve morfoloji
├── 15_ders/                # Kontur bulma, alan filtresi, bounding box ve centroid
├── 16_ders/                # MerkezIzleyici ile nesne takibi ve çizgi sayacı
├── 17_ders/                # CustomTkinter masaüstü GUI iskeleti ve fare ile ROI
├── 18_ders/                # KVKK yüz/plaka tespiti ve anonimleştirme (blur/mozaik/kapat)
├── 19_ders/                # Su üstü hedef tespiti (LAB+CLAHE, HSV, MOG2 kesişim)
├── 20_ders/                # Otonom karar destek sistemi, HUD, hız/mesafe ve telemetri
├── 21_ders/                # YOLOv8 canlı tespit, güven eşiği ve model kıyaslama
├── 22_ders/                # YOLOv8 + ByteTrack şerit sayımı ve trafik analizi JSON
├── EvOrnek/                # Öğrenilenlerin birleştirildiği kişisel pratik ve AI uygulamaları
└── README.md               # Proje dokümantasyonu
├── face_finding/ 
├── Classification/ 
```

---

## 📚 Adım Adım Workshop Modülleri ve Kazanımlarım

### 1️⃣ [01_ders](./01_ders) — Görüntülerin Matematiği ve Hata Yönetimi
* **Ne Öğrendim?** Bir görseli diskten okumayı (`cv2.imread`), `.shape` ile boyut/kanal analizini çıkarmayı ve dosya bulunamadığında programın çökmemesi için NumPy ile sıfırdan geometrik şekilli bir yedek tuval oluşturmayı öğrendim.
* **Çalıştırma:** `python 01_ders/_1_ders.py`

### 2️⃣ [02_ders](./02_ders) — Modüler Kodlama ve Canlı Kamera Akışı
* **Ne Öğrendim?** Statik görsel işleme ile canlı kamera akışını (`cv2.VideoCapture`) ayrı fonksiyonlar altında modüler hale getirmeyi, gelen her kareyi anlık boyutlandırmayı (`cv2.resize`) ve ayna efekti (`cv2.flip`) vermeyi uyguladım.
* **Çalıştırma:** `python 02_ders/_2_ders.py`

### 3️⃣ [03_ders](./03_ders) — Bölgesel Odaklanma (ROI) ve Geometrik Dönüşümler
* **Ne Öğrendim?** Görüntü üzerinde belirli bir ilgi alanını (ROI) seçip sadece o bölgeye **Gaussian Blur** ile sansür uygulamayı, `cv2.warpAffine` ile açısal döndürme yapmayı ve merkez odaklı 2x dijital zoom algoritması yazmayı kavradım.
* **Çalıştırma:** `python 03_ders/_3_Ders.py`

### 4️⃣ [04_ders](./04_ders) — Piksel Aritmetiği ve Etkileşimli Filigran (Watermark)
* **Ne Öğrendim?** Standart NumPy toplama işlemindeki taşma (modulo) hatası ile OpenCV'nin doygunluk (`cv2.add`) mantığı arasındaki kritik farkı deneyimledim. Klavye tuşlarıyla parlaklığı ve saydamlığı anlık değişen etkileşimli bir filigran sistemi geliştirdim.
* **Çalıştırma:** `python 04_ders/_4_Ders.py`

### 5️⃣ [05_ders](./05_ders) — Canny Kenar Tespiti ve Video Kayıt Pipeline'ı
* **Ne Öğrendim?** Görüntüyü gri tonlamaya çevirip gürültüden arındırdıktan sonra **Canny** algoritması ile nesne sınırlarını çıkarmayı ve işlenen bu canlı görüntüyü `mp4v` kodeği ile video dosyası olarak kaydetmeyi öğrendim.
* **Çalıştırma:** `python 05_ders/_5_Ders.py`

### 6️⃣ [06_ders](./06_ders) — Histogram Analizi ve Teşhisi
* **Ne Öğrendim?** `cv2.calcHist` ile parlaklık dağılımını çıkarıp ortalama (`mean`) ve standart sapma (`std`) değerlerine göre görüntünün karanlık, parlak, düşük kontrastlı veya iyi pozlanmış olduğunu otomatik teşhis etmeyi öğrendim.
* **Çalıştırma:** `python _6_Ders.py`

### 7️⃣ [07_ders](./07_ders) — Histogram Germe, Eşitleme ve CLAHE
* **Ne Öğrendim?** Düzgün ve dengesiz aydınlatmalı sahnelerde doğrusal germe (`cv2.normalize`), global eşitleme (`cv2.equalizeHist`) ve yerel kontrast artıran **CLAHE** yöntemlerini karşılaştırdım; renkli görüntülerde BGR yerine **LAB** uzayının L kanalına CLAHE uygulamanın önemini kavradım.
* **Çalıştırma:** `python _7_Ders.py`

### 8️⃣ [08_ders](./08_ders) — Canlı Histogram Analizi
* **Ne Öğrendim?** Canlı kamera veya yedek video akışı üzerinde `o`, `g`, `e`, `c` tuşlarıyla anlık olarak orijinal, germe, eşitleme ve CLAHE kipleri arasında geçiş yaparak histogram değişimini gerçek zamanlı gözlemledim.
* **Çalıştırma:** `python _8_Ders.py`

### 9️⃣ [09_ders](./09_ders) — Gürültü Türleri ve Filtre Yarışı (PSNR)
* **Ne Öğrendim?** Sentetik **Gaussian** ve **tuz-biber** gürültülerine karşı Ortalama, Gauss ve Medyan filtrelerini **PSNR (dB)** metriğiyle yarıştırdım; tuz-biber gürültüsünde Medyan filtrenin açık ara üstün olduğunu doğruladım.
* **Çalıştırma:** `python _9_Ders.py`

### 🔟 [10_ders](./010_ders) — Canlı Gürültü Temizleme ve Bilateral Filtre
* **Ne Öğrendim?** Canlı akışta Ortalama, Gauss, Medyan ve kenar koruyan **Bilateral** filtreleri FPS ve Laplacian keskinlik ölçümüyle karşılaştırdım; `cv2.absdiff` paneli ile filtrenin sildiği detayları görselleştirdim.
* **Çalıştırma:** `python _10_ders.py`

### 1️⃣1️⃣ [11_ders](./011_ders) — Kenar Algılama: Sobel ve Canny
* **Ne Öğrendim?** `cv2.Canny` öncesinde neden **Gaussian Blur** gerektiğini, **Sobel X** (dikey) ve **Sobel Y** (yatay) türevlerinin farkını ve Canny alt/üst eşik oranının (`alt ≈ üst / 2`) kenar sayısına etkisini analiz ettim.
* **Çalıştırma:** `python _11_ders.py`

### 1️⃣2️⃣ [12_ders](./012_ders) — Sabit, Otsu ve Adaptif Eşikleme
* **Ne Öğrendim?** Dengesiz aydınlatılmış sahnelerde Sabit Eşik, otomatik **Otsu** ve **Adaptif Eşikleme** (`GAUSSIAN_C` / `MEAN_C`) yöntemlerini 2×2 canlı panelde karşılaştırıp blok boyutu ve `C` sabiti etkisini test ettim.
* **Çalıştırma:** `python _12_ders.py`

### 1️⃣3️⃣ [13_ders](./013_ders) — Morfolojik İşlemler
* **Ne Öğrendim?** Gürültülü ve delikli bir ikili maskede Aşınma (`erode`), Genişleme (`dilate`), Açma (`MORPH_OPEN`) ve Kapama (`MORPH_CLOSE`) işlemlerini uygulayarak **açma + kapama** reçetesiyle `1 parça, 0 delik` hedefine ulaştım.
* **Çalıştırma:** `python _13_Ders.py`

### 1️⃣4️⃣ [14_ders](./014_ders) — HSV Renk Maskesi ve Morfoloji
* **Ne Öğrendim?** Trackbar kaydırıcılarıyla **HSV** aralığını canlı ayarlamayı, ekran ortasındaki cismin rengini `p` tuşuyla öğrenmeyi, kırmızı renk sarmalını (`H alt > H ust`) iki aralık birleştirerek çözmeyi ve morfolojinin maske temizliğine etkisini uyguladım.
* **Çalıştırma:** `python _14_Ders.py`

### 1️⃣5️⃣ [15_ders](./015_ders) — Kontur, Bounding Box ve Centroid
* **Ne Öğrendim?** `cv2.findContours`, alan filtresi (`contourArea`), sınırlayıcı kutu (`boundingRect`) ve görüntü momentleri (`moments`) ile nesne ağırlık merkezi (centroid) ve en/boy oranı hesaplamayı öğrendim.
* **Çalıştırma:** `python _15_Ders.py`

### 1️⃣6️⃣ [16_ders](./016_ders) — Nesne Takibi (Tracking) ve Çizgi Sayacı
* **Ne Öğrendim?** Öklid mesafesi tabanlı `MerkezIzleyici` sınıfıyla nesnelere kareler boyunca sabit ID atamayı, yörünge izi çizmeyi ve `CizgiSayaci` ile belirlenen çizgiden aşağı/yukarı geçen nesneleri saymayı geliştirdim.
* **Çalıştırma:** `python _16_Ders.py`

### 1️⃣7️⃣ [17_ders](./17_ders) — CustomTkinter Görüntü İşleme Arayüzü
* **Ne Öğrendim?** `customtkinter` ve `PIL` kullanarak video/kamera oynatma, parlaklık/kontrast/eşik kaydırıcıları, fare ile poligon ROI (şerit) çizimi, ekran görüntüsü alma ve MP4 video kaydı yapabilen bir masaüstü kontrol paneli tasarladım.
* **Çalıştırma:** `python _17_Ders.py`

### 1️⃣8️⃣ [18_ders](./018_ders) — KVKK Yüz ve Plaka Maskeleme
* **Ne Öğrendim?** Haar Cascade ile yüz, Canny + morfolojik kapama ile plaka adayı tespit edip **blur**, **mozaik** ve **düz kapatma** yöntemleriyle anonimleştirme yapmayı uyguladım.
* **Çalıştırma:** `python _18_Ders.py`

### 1️⃣9️⃣ [19_ders](./019_ders) — Su Üstü Hedef Tespiti
* **Ne Öğrendim?** **LAB + CLAHE** aydınlatma dengeleme, HSV su rengi öğrenme, parlama bastırma, ufuk üstü maskeleme ve **MOG2** arka plan çıkarmayı birleştirerek renk, hareket ve kesişim kiplerinde hedef tespiti yaptım.
* **Çalıştırma:** `python _19_Ders.py`

### 2️⃣0️⃣ [20_ders](./020_ders) — Otonom Karar Destek Sistemi
* **Ne Öğrendim?** Su üstü hedef tespitini ve `MerkezIzleyici`'yi **yönlendirme komutu (`SOLA DON` / `ILERI GIT` / `SAGA DON`)**, pinhole kamera kalibrasyonuyla mesafe/hız tahmini, poligon yasak bölge ihlal alarmı, HUD ve `telemetri.json` kaydı ile birleştirdim.
* **Çalıştırma:** `python _20_ders.py`

### 2️⃣1️⃣ [21_ders](./021_ders) — YOLOv8 ile Canlı Nesne Tespiti
* **Ne Öğrendim?** `ultralytics` **YOLOv8** (`yolov8n.pt` / `yolov8s.pt`) ile trafik sınıflarını tespit etmeyi, farklı güven eşiklerinin (`conf`) sonuçlara etkisini incelemeyi ve CPU/GPU çıkarım hızını (FPS) kıyaslamayı öğrendim.
* **Çalıştırma:** `python _21_ders.py`

### 2️⃣2️⃣ [22_ders](./022_ders) — Gerçek Zamanlı Yol Güvenliği ve ByteTrack
* **Ne Öğrendim?** **YOLOv8 + ByteTrack** (`model.track`) ile sol/sağ şerit poligonlarında anlık ve toplam benzersiz araç sayımı, yoğunluk etiketi (`AKICI` / `ORTA` / `YOGUN`), kare atlama optimizasyonu ve `trafik_analizi.json` raporlaması gerçekleştirdim.
* **Çalıştırma:** `python _22_ders.py`

---

## 🚀 Pekiştirme ve Kişisel Uygulamalar: [EvOrnek](./EvOrnek)

Workshop derslerinde öğrendiğim temel fonksiyonları birleştirerek kendi başıma geliştirdiğim ve gerçek dünya problemlerine uyarladığım uygulamalar:

| Uygulama | Geliştirdiğim Özellik | Uygulanan Teknik / Algoritma |
| :--- | :--- | :--- |
| **`cameraPractice.py`** | Donanım bağlantısı ve sızıntısız bellek/pencere yönetimi | `VideoCapture`, `release`, `destroyAllWindows` |
| **`filtre.py`** | Canlı yayında renk uzayı dönüşümleri ve yumuşatma filtreleri | `BGR2GRAY`, `HSV`, `Gaussian/Median Blur` |
| **`hareket.py`** | Sabit kamerada sahneye giren hareketli nesneleri algılama | `cv2.absdiff`, `threshold`, `findContours` |
| **`yuz_takip.py`** | Gerçek zamanlı insan yüzü tespiti ve çerçeveleme | `Haar Cascade` (`detectMultiScale`) |
| **`finger_counter.py`** | El eklemlerini takip ederek açık parmak sayısını hesaplama | `MediaPipe Tasks API` (21 3B Landmark) |

### 🧩 Geliştirme Sürecinde Çözdüğüm Teknik Zorluklar
* **Ayna Görüntüsü Koordinat Kalibrasyonu:** Kullanıcı deneyimi için görüntüyü yatayda çevirdiğimde (`cv2.flip`), parmak sayacı uygulamasındaki başparmak sağ/sol X-ekseni kontrolünün tersine döndüğünü fark edip koordinat mantığını yeniden kalibre ettim.
* **Performans (FPS) Optimizasyonu:** Hareket algılama ve yüz tespiti algoritmalarını 3 kanallı renkli görüntüler yerine tek kanallı gri tonlamalı kareler üzerinde çalıştırarak işlem yükünü azalttım ve akıcı bir FPS elde ettim.

---

## 🛠️ Kurulum ve Çalıştırma

Projeleri kendi ortamınızda test etmek için:

1. **Depoyu klonlayın:**
   ```bash
   git clone https://github.com/BekaDev005/Workshop-IYC-OpenCV.git
   cd Workshop-IYC-OpenCV
   ```

2. **Gerekli kütüphaneleri kurun:**
   ```bash
   pip install opencv-python numpy mediapipe
   # GUI (17. ders) için:
   pip install customtkinter pillow
   # YOLOv8 ve ByteTrack (21-22. dersler) için:
   pip install ultralytics lap
   ```

3. **Herhangi bir dersi veya uygulamayı çalıştırın:**
   ```bash
   python 04_ders/_4_Ders.py
   # veya
   python _20_ders.py
   # veya
   python EvOrnek/finger_counter.py
   ```
   *(Not: Canlı kamera pencerelerini güvenli şekilde kapatmak için **`q`** veya **`ESC`** tuşlarını kullanabilirsiniz.)*
