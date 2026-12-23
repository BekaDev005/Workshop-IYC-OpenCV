# 18. Ders: KVKK Yüz ve Plaka Maskeleme (`_18_Ders.py`)

## 1. Dosyanın Amacı
Haar Cascade ile **yüz** ve Canny + morfolojik kapama + en/boy/doluluk filtresiyle **plaka adayı** tespit edip üç farklı yöntemle (**Bulanıklaştırma / `blur`**, **Pikselleştirme / `mozaik`**, **Düz Kapatma / `kapat`**) anonimleştirme yapar.

## 2. Terminal Çıktısı (Yapay Plaka Sahnesi)
```text
==============================================================
 KVKK MASKELEME YÖNTEMLERİ
==============================================================
  Tespit edilen plaka adayı: 3
  blur   : doğal görünür, hafif uygulanırsa geri alınabilir
  mozaik : maskelendiği belli olur, güvenli
  kapat  : geri döndürülemez, en güvenli
```

## 3. Görsel Çıktı
![KVKK Maskeleme](gorseller/18_ders_kvkk.png)
