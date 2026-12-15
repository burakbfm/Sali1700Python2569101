# GÖREV 1 | Turnuva Liderlik Tablosu (15 dk)

# İstenen: Oyuncuların isimlerini ve puanlarını ekrana yazdır. En yüksek puanı belirle.

isimler = ["Ali", "Ayşe", "Can","Deniz","Burak"]
puanlar = [40, 75, 90,55,75]

for x in range(len(isimler)):
    print(isimler[x], ":", puanlar[x])

print("En yüksek puan:", max(puanlar))


# ⭐ Bonus – Başarılı Oyuncuları Say
# 70 ve üzeri puan alan kaç oyuncu bulunduğunu hesapla.

print("----- BAŞARILI ÖĞRENCİLER LİSTESİ -----")
sayac = 0
for x in range(len(isimler)):
    if puanlar[x] >=70:
        sayac +=1
        print(isimler[x])

print("Başarılı Oyuncuların sayısı:", sayac)
