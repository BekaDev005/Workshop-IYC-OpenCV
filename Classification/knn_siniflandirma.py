import os
import cv2
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix

# 1. ÖZELLİK ÇIKARTMA (Gri Tonlama + Parlaklık Histogramı)
def ozellik_cikar(veri_yolu):
    ozellikler = []
    etiketler = []
    
    # 'elma' ve 'armut' klasörlerini otomatik okur
    for sinif in os.listdir(veri_yolu):
        sinif_klasoru = os.path.join(veri_yolu, sinif)
        if not os.path.isdir(sinif_klasoru):
            continue
            
        for dosya_adi in os.listdir(sinif_klasoru):
            resim_yolu = os.path.join(sinif_klasoru, dosya_adi)
            
            # Resmi gri tonlamaya çevirerek oku
            gri_resim = cv2.imread(resim_yolu, cv2.IMREAD_GRAYSCALE)
            if gri_resim is None:
                print(f"Uyarı: {dosya_adi} okunamadı, atlanıyor.")
                continue
            
            # 256 bin'lik parlaklık histogramı çıkart
            hist = cv2.calcHist([gri_resim], [0], None, [256], [0, 256])
            
            # Normalize et ve tek boyutlu vektöre dönüştür
            cv2.normalize(hist, hist)
            ozellikler.append(hist.flatten())
            etiketler.append(sinif)

    return np.array(ozellikler), np.array(etiketler)

# Verileri yükle
X, y = ozellik_cikar("veriSeti")
print(f"Başarıyla okunan toplam fotoğraf sayısı: {len(X)} (20 Elma + 20 Armut olmalı)")

# 40 fotoğrafın %80'i (32 foto) eğitim, %20'si (8 foto) test için ayrılır
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 2. MODEL EĞİTİMİ (K-NN)
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_egitim, y_egitim)

# 3. TEST VE RAPORLAMA (Tek satırda Confusion Matrix ve Classification Report)
y_tahmin = knn.predict(X_test)
print("\n--- MODEL DEĞERLENDİRME SONUÇLARI ---\n", confusion_matrix(y_test, y_tahmin), "\n\n", classification_report(y_test, y_tahmin))













































# import os
# import cv2
# import numpy as np
# from sklearn.model_selection import train_test_split
# from sklearn.neighbors import KNeighborsClassifier
# from sklearn.metrics import classification_report, confusion_matrix

# # 1. ÖZELLİK ÇIKARTMA (Gri Tonlama + Parlaklık Histogramı)
# def ozellik_cikar(veri_yolu):
#     ozellikler = []
#     etiketler = []
#     siniflar = os.listdir(veri_yolu)  # Klasör isimlerini sınıf etiketi olarak alır (örn: ['armut', 'elma'])

#     for sinif in siniflar:
#         sinif_klasoru = os.path.join(veri_yolu, sinif)
#         if not os.path.isdir(sinif_klasoru):
#             continue
            
#         for dosya_adi in os.listdir(sinif_klasoru):
#             resim_yolu = os.path.join(sinif_klasoru, dosya_adi)
            
#             # Resmi doğrudan gri tonlamalı (grayscale) olarak oku
#             gri_resim = cv2.imread(resim_yolu, cv2.IMREAD_GRAYSCALE)
#             if gri_resim is None:
#                 continue
            
#             # 256 bin'lik parlaklık histogramı hesapla (0-256 aralığı)
#             hist = cv2.calcHist([gri_resim], [0], None, [256], [0, 256])
            
#             # Farklı çözünürlükteki resimlerin etkilenmemesi için normalize et ve düzleştir (1D vektör)
#             cv2.normalize(hist, hist)
#             ozellik_vektoru = hist.flatten()
            
#             ozellikler.append(ozellik_vektoru)
#             etiketler.append(sinif)

#     return np.array(ozellikler), np.array(etiketler)

# # Verileri yükle ve özellik vektörlerine dönüştür
# veri_klasoru = "veri_seti"
# X, y = ozellik_cikar(veri_klasoru)

# print(f"Toplam işlenen görüntü sayısı: {len(X)}")
# print(f"Her görüntünün özellik vektörü boyutu: {X.shape[1]}\n")

# # Veriyi %80 Eğitim, %20 Test olarak ayır
# X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# # 2. MODEL EĞİTİMİ (K-NN Algoritması)
# knn = KNeighborsClassifier(n_neighbors=3, metric='euclidean')
# knn.fit(X_egitim, y_egitim)

# # 3. TEST VE RAPORLAMA
# y_tahmin = knn.predict(X_test)

# # İpucundaki gibi tek satırda Confusion Matrix ve Classification Report (Precision, Recall, F1, Accuracy)
# print("Confusion Matrix ve Sınıflandırma Raporu:\n", confusion_matrix(y_test, y_tahmin), "\n\n", classification_report(y_test, y_tahmin))