# 13. Ders: Morfolojik İşlemler (`_13_Ders.py`)

## 1. Dosyanın Amacı
Hem dışarıda beyaz gürültü lekeleri hem de içinde siyah delikler/çatlak bulunan sorunlu bir ikili (binary) maskeyi **Aşınma (`erode`)**, **Genişleme (`dilate`)**, **Açma (`OPEN`)** ve **Kapama (`CLOSE`)** ile temizleyip ideal sonuca (**1 parça, 0 delik**) ulaştırır.

## 2. Standart Reçete
- **Açma (`MORPH_OPEN`, 5×5):** Dışarıdaki küçük beyaz gürültü lekelerini temizler.
- **Kapama (`MORPH_CLOSE`, 13×13):** Nesne içindeki siyah delikleri ve çatlağı kapatır.
- İkisi sırayla (`OPEN` -> `CLOSE`) uygulandığında **1 parça, 0 delik** hedefi yakalanır.

## 3. Terminal Çıktısı
```text
================================================================
 MORFOLOJİK İŞLEMLER - PARÇA ve DELİK SAYISI
================================================================
  (İdeal sonuç: 1 parça, 0 delik.)

  Orijinal maske           ->  61 parca   5 delik   beyaz oran: % 32.1
  Asinma 5x5               ->   2 parca   5 delik   beyaz oran: % 29.4
  Genisleme 5x5            ->  57 parca   6 delik   beyaz oran: % 36.1
  Acma 5x5                 ->   2 parca   5 delik   beyaz oran: % 31.6
  Kapama 13x13             ->  54 parca   0 delik   beyaz oran: % 33.2
  RECETE (acma+kapama)     ->   1 parca   0 delik   beyaz oran: % 32.6
```

## 4. Görsel Çıktı
<img width="1140" height="680" alt="13_ders_morfoloji" src="https://github.com/user-attachments/assets/aaa3dec4-4426-4bd2-9f54-1161e6cbdc3c" />

