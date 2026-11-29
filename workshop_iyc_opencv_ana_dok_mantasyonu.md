# 👁️ Workshop-IYC-OpenCV — Öğrenme Yolculuğu ve Bilgisayarla Görme Portfolyosu

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Matris_%C4%B0%C5%9Flemleri-013243?style=for-the-badge&logo=numpy&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Tasks_API-orange?style=for-the-badge)

Bu depo, **IYC OpenCV Workshop** sürecinde sıfırdan başlayarak gerçek zamanlı **Bilgisayarla Görme (Computer Vision)** uygulamaları geliştirme yolunda edindiğim pratik deneyimleri, öğrendiğim temel algoritmaları ve pekiştirme amaçlı geliştirdiğim kendi projelerimi (`EvOrnek`) içermektedir.

Workshop boyunca görüntülerin arka planda aslında nasıl birer sayısal matris olduğunu kavradım ve pikselleri manipüle etmekten yapay zeka tabanlı canlı el/yüz takibine uzanan kapsamlı bir temel oluşturdum.

---

## 🎯 Kazanılan Yetenekler ve Teknik Beceriler (Skills)

Bu eğitim ve uygulama süreci sonunda aşağıdaki yetkinlikleri kazandım:

* **Görüntü Matrisi ve Veri Yapısı Hakimiyeti:** Görüntülerin 3 boyutlu NumPy dizileri (Yükseklik, Genişlik, BGR Kanalları) olarak nasıl temsil edildiğini öğrendim; piksel bazlı okuma, yazma ve dilimleme (slicing) işlemlerini uygulayabiliyorum.
* **Gerçek Zamanlı Video İşleme Pipeline'ı Kurma:** Web kamerasından (`cv2.VideoCapture`) veya video dosyalarından canlı akış almayı, kare hızını (FPS) koruyarak gerçek zamanlı filtreler uygulamayı ve işlenen çıktıyı `cv2.VideoWriter` ile diske kaydetmeyi öğrendim.
* **Savunmacı Programlama ve Hata Yönetimi (Fallback):** Dosya yolu hataları veya kamera bağlantı sorunlarında uygulamanın çökmesini önlemek için NumPy ile yedek (fallback) test tuvalleri oluşturmayı ve dinamik dosya yolu (`os.path`) çözümlemeyi deneyimledim.
* **Uzamsal Dönüşümler ve Piksel Aritmetiği:** Afin dönüşümleri (döndürme, ölçekleme), bölgesel odaklanma (ROI) ve taşma (overflow) hatalarını önleyen doygunluk tabanlı piksel aritmetiği (`cv2.add`, `cv2.addWeighted`) ile dinamik filigran ekleme mantığını kavradım.
* **Klasik ve Modern Nesne Tespiti:** Kare farkı (`absdiff`) ve kontur analizi ile hareket algılamayı, **Haar Cascade** sınıflandırıcıları ile yüz tespitini ve **MediaPipe Tasks API** kullanarak derin öğrenme tabanlı 3B el eklem (landmark) çıkarımı ile parmak saymayı uyguladım.

---

## 📂 Proje Yapısı

```text
Workshop-IYC-OpenCV/
├── 01_ders/                # Görüntü okuma, matris künyesi ve fallback tuval üretimi
├── 02_ders/                # Fonksiyonel yapı ve gerçek zamanlı kamera akışı
├── 03_ders/                # ROI seçimi, Gaussian Blur, döndürme ve dijital zoom
├── 04_ders/                # Piksel taşması (overflow) analizi ve etkileşimli filigran
├── 05_ders/                # Canny kenar tespiti ve gerçek zamanlı video kayıt sistemi
├── EvOrnek/                # Öğrenilenlerin birleştirildiği kişisel pratik ve AI uygulamaları
└── README.md               # Proje dokümantasyonu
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
   ```

3. **Herhangi bir dersi veya uygulamayı çalıştırın:**
   ```bash
   python 04_ders/_4_Ders.py
   # veya
   python EvOrnek/finger_counter.py
   ```
   *(Not: Canlı kamera pencerelerini güvenli şekilde kapatmak için **`q`** veya **`ESC`** tuşlarını kullanabilirsiniz.)*