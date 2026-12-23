# 15. Ders: Kontur, Bounding Box ve Centroid (`_15_Ders.py`)

## 1. Dosyanın Amacı
Gürültülü bir sahnede **eşikleme -> morfoloji -> kontur bulma -> alan filtresi** adımlarını uygulayarak gerçek nesneleri tespit eder, sınırlayıcı kutularını (`boundingRect`), ağırlık merkezlerini (`moments` / centroid) ve en/boy oranlarını çizer.

## 2. Terminal Çıktısı
```text
==================================================================
 ALAN FİLTRESİNİN ÖNEMİ
==================================================================
  asgari_alan =     0  ->  ham kontur:  50   kabul edilen nesne: 50
  asgari_alan =    20  ->  ham kontur:  50   kabul edilen nesne: 23
  asgari_alan =    50  ->  ham kontur:  50   kabul edilen nesne:  5
  asgari_alan =   800  ->  ham kontur:  50   kabul edilen nesne:  4
  asgari_alan =  5000  ->  ham kontur:  50   kabul edilen nesne:  3

==================================================================
 BULUNAN NESNELER  (alana göre büyükten küçüğe)
==================================================================
  #0  kutu=( 56, 69,136,133)  alan= 17435  merkez=(124,135)  en/boy=1.02
  #1  kutu=(242, 72,124,117)  alan= 10798  merkez=(300,130)  en/boy=1.06
  #2  kutu=(390, 90, 85, 86)  alan=  6822  merkez=(430,132)  en/boy=0.99
  #3  kutu=(112,251, 73, 69)  alan=  3694  merkez=(149,285)  en/boy=1.06
```

## 3. Görsel Çıktı
Solda morfoloji sonrası maske, sağda ise alan filtresinden geçmiş 4 nesnenin kutuları, alanları, merkez artı işaretleri ve en/boy oranları yer alır:
<img width="1040" height="360" alt="15_ders_kontur" src="https://github.com/user-attachments/assets/1b05b4d5-a534-42f9-9abe-63ac7693b726" />

