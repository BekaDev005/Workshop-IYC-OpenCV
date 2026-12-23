# 📹 CCTV Face Monitor (Gerçek Zamanlı Yüz Tanıma Paneli)

Bu proje, **Streamlit**, **OpenCV** ve **`face_recognition`** kütüphaneleri kullanılarak geliştirilmiş gerçek zamanlı bir yüz tanıma ve güvenlik izleme uygulamasıdır. Web kamerası veya IP kameralar (**RTSP**) üzerinden gelen video akışını analiz ederek, yüklenen referans fotoğraflardaki kişiyi tespit eder ve eşleşme durumunda otomatik olarak ekran görüntüsü kaydeder.

---

## 🖼️ Uygulama Görseli

<!-- Kendi ekran görüntünüzü proje klasörüne ekleyip aşağıdaki dosya yolunu güncelleyin -->
![CCTV Face Monitor Arayüzü](assets/screenshot.png)

*(Yukarıdaki görsel yolunu kendi ekran görüntünüzün bulunduğu konuma göre — örneğin `gorsel.png` — güncelleyebilirsiniz.)*

---

## ✨ Temel Özellikler

* **Çoklu Referans Fotoğraf Desteği:** Daha yüksek doğruluk için aynı kişiye ait 3–5 farklı fotoğraf (önden, profilden, gözlüklü/gözlüksüz vb.) yükleyebilirsiniz.
* **Çok İş Parçacıklı (Multi-threaded) Video Akışı:** `VideoStream` sınıfı sayesinde kamera görüntüsü arka planda ayrı bir iş parçacığında okunur; gecikme azalır ve bağlantı kopmalarında otomatik yeniden bağlanma denenir.
* **Web Kamerası ve RTSP Desteği:** Yerel web kamerası (`0`) veya IP güvenlik kameraları (`rtsp://...`) ile doğrudan çalışabilir.
* **İlgi Alanı (ROI - Region of Interest):** Yalnızca belirlenen dikdörtgen bölge içinde yüz araması yaparak işlemci (CPU) yükünü düşürür ve yanlış alarmları azaltır.
* **Akıllı Eşleşme ve Doğrulama:**
  * Yüz mesafesini yüzde (`%`) cinsinden benzerlik skoruna dönüştürür.
  * Yanlış pozitifleri önlemek için ardışık kare doğrulaması (`confirm_frames`) yapar.
  * Bildirimler arasında bekleme süresi (`alert_cooldown`) tanımlar.
* **Performans Optimizasyonu:** Her $N$. kareyi işleyerek ve görüntüyü analiz öncesi $\%50$ oranında küçülterek CPU üzerinde akıcı çalışır.
* **Otomatik Alarm Kaydı:** Eşleşme doğrulandığında, üzerinde yüz çerçevesi ve benzerlik oranı çizili olan kare `alerts/` klasörüne zaman damgasıyla kaydedilir ve arayüzdeki sağ panelde listelenir.

---

## 🛠️ Gereksinimler

* Python 3.8 veya üzeri
* Gerekli Python kütüphaneleri:
  * `streamlit`
  * `opencv-python`
  * `numpy`
  * `face_recognition`
  * `Pillow`

> **Not:** `face_recognition` kütüphanesi `dlib` gerektirir. Windows kullanıyorsanız `dlib` kurulumu için sisteminizde C++ derleyicisinin (Visual Studio Build Tools) ve `cmake`'in kurulu olması gerekebilir.

---

## 🚀 Kurulum

1. Proje dosyalarını bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone <repo-url>
   cd <proje-klasoru>
   ```

2. Sanal ortam oluşturup aktif edin (önerilir):
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install streamlit opencv-python numpy face_recognition Pillow
   ```

---

## 💻 Kullanım

Uygulamayı başlatmak için terminalde aşağıdaki komutu çalıştırın:

```bash
streamlit run face_finding.py
```

Tarayıcınızda açılan panelin sol kenar çubuğundan şu ayarları yapabilirsiniz:

1. **Referans Fotoğraflar (Эталонные фото):** Aramak istediğiniz kişiye ait net yüz fotoğraflarını (`jpg`, `jpeg`, `png`) yükleyin.
2. **Video Kaynağı (Источник видео):** Yerel web kamerasını veya IP kamera RTSP adresini girin.
   * Örnek RTSP formatı: `rtsp://kullanici:sifre@192.168.1.100:554/stream1`
3. **Algılama Parametreleri (Параметры детекции):**
   * **Benzerlik Eşiği (%):** Varsayılan `75%` (güvenlik kameraları için `75–80%` önerilir).
   * **Doğrulama Kare Sayısı:** Alarm vermeden önce üst üste kaç karede eşleşme gerektiğini belirler.
   * **Bildirim Bekleme Süresi (sn):** Aynı kişi için tekrar kayıt alınmadan önce geçecek süre.
   * **Kare Atlama (Her N. kare):** Performans için kaç karede bir yüz analizi yapılacağını seçer.
4. **İlgi Alanı (ROI):** Aktif edildiğinde $X$ ve $Y$ kaydırıcılarıyla sadece belirli bir bölgeyi tarayabilirsiniz.
5. **Başlat / Durdur:** `▶️ Старт` butonu ile izlemeyi başlatın, `⏹️ Стоп` ile durdurun.

---

## 📁 Proje Yapısı

```text
.
├── face_finding.py     # Ana Streamlit uygulaması ve yüz tanıma motoru
├── alerts/             # Tespit edilen eşleşme görüntülerinin kaydedildiği klasör (otomatik oluşur)
└── README.md           # Proje dokümantasyonu
```

---

## ⚠️ Bilinen Notlar ve Güvenlik

* Uygulama arayüzü şu an **Rusça** metinler içermektedir. İsterseniz `face_finding.py` içindeki `st.*` etiketlerini Türkçeye çevirebilirsiniz.
* IP kamera bağlantısında RTSP şifrenizi herkese açık repolarda paylaşmamaya dikkat edin.