# 🍎🍐 K-NN ve Parlaklık Histogramı ile Meyve Sınıflandırma

Bu proje, görüntü işleme (OpenCV) ve makine öğrenmesi (Scikit-Learn) tekniklerini kullanarak **Elma** ve **Armut** fotoğraflarını sınıflandıran bir Python uygulamasıdır.

---

## 📌 Proje Özeti

Görüntüler doğrudan pikseller üzerinden değil, **gri tonlama (grayscale)** ve **256 bin'lik parlaklık histogramı** çıkarılarak sayısal özellik vektörlerine dönüştürülür. Ardından **K-Nearest Neighbors (K-NN)** algoritması ile eğitim ve test işlemleri gerçekleştirilir.

---

## 📂 Klasör Yapısı

Projenin sorunsuz çalışması için klasör yapısının aşağıdaki gibi olması gerekmektedir:

```text
proje_klasoru/
│
├── knn_siniflandirma.py
├── README.md
└── veriSeti/
    ├── elma/
    │   ├── elma1.jpg
    │   ├── elma2.jpg
    │   └── ... (20 adet görsel)
    └── armut/
        ├── armut1.jpg
        ├── armut2.jpg
        └── ... (20 adet görsel)
```

---

## 🛠️ Gereksinimler ve Kurulum

Projeyi çalıştırmak için Python 3.x ve aşağıdaki kütüphanelerin kurulu olması gerekir:

* `opencv-python`
* `numpy`
* `scikit-learn`

Kütüphaneleri tek komutla yüklemek için:

```bash
pip install opencv-python numpy scikit-learn
```

---

## 🚀 Çalıştırma

Gerekli kütüphaneler kurulduktan ve `veriSeti` klasörü hazırlandıktan sonra terminal üzerinden şu komutu çalıştırın:

```bash
python knn_odev.py
```

---

## ⚙️ Kodun Çalışma Adımları

### 1. Özellik Çıkarma (`ozellik_cikar`)
* `veriSeti` klasörü altındaki alt klasör isimleri (`elma`, `armut`) otomatik olarak **sınıf etiketi** kabul edilir.
* Her görsel `cv2.IMREAD_GRAYSCALE` parametresi ile gri tonlamalı olarak okunur.
* `cv2.calcHist` ile `[0, 256]` aralığında **256 bin'lik parlaklık histogramı** hesaplanır.
* Farklı çözünürlükteki görsellerin histogram değerlerini dengelemek için `cv2.normalize` ile normalizasyon uygulanır.
* `flatten()` metodu ile histogram tek boyutlu (1D) bir özellik vektörüne dönüştürülür.

### 2. Veri Setinin Ayrılması
* Toplam 40 görsel, `train_test_split` kullanılarak:
  * **%80 Eğitim** (32 görsel)
  * **%20 Test** (8 görsel)
  olarak ayrılır. `stratify=y` parametresi sayesinde her iki sınıftan da dengeli dağılım sağlanır.

### 3. Model Eğitimi (K-NN)
* `KNeighborsClassifier(n_neighbors=3)` modeli oluşturulur.
* Eğitim verileri (`X_egitim`, `y_egitim`) ile model eğitilir (`fit`).

### 4. Test ve Değerlendirme
* Test verileri üzerinde tahmin (`predict`) yapılır.
* Konsola şu iki değerlendirme çıktısı yazdırılır:
  * **Confusion Matrix (Karmaşıklık Matrisi):** Doğru ve yanlış sınıflandırılan örnek sayılarını gösterir.
  * **Classification Report:** `precision`, `recall`, `f1-score` ve `accuracy` metriklerini içerir.

---

## 📊 Örnek Çıktı Formatı

```text
Başarıyla okunan toplam fotoğraf sayısı: 40 (20 Elma + 20 Armut olmalı)

--- MODEL DEĞERLENDİRME SONUÇLARI ---
 [[3 1]
  [0 4]]

              precision    recall  f1-score   support

       armut       1.00      0.75      0.86         4
       elma       0.80      1.00      0.89         4

    accuracy                           0.88         8
   macro avg       0.90      0.88      0.87         8
weighted avg       0.90      0.88      0.87         8
```

*(Not: Yukarıdaki metrikler örnek amaçlıdır; kendi veri setinize göre değişiklik gösterecektir.)*


## 📊 Örnek Görsel Çıktı Formatı
<img width="1915" height="941" alt="gorssel1" src="https://github.com/user-attachments/assets/34fcf1e7-0a90-4593-b96d-82f010f32ad7" />

