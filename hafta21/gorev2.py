# GÖREV 2 | Fonksiyonla Başarı Hesapla (20 dk)

# İstenen: Parametre olarak bir puan listesi ve başarı sınırı alan basarili_say fonksiyonunu yaz. Başarılı oyuncu sayısını return ile döndür.

def basarili_say(punlar,sinir):
    sayac = 0
    for puan in punlar:
        if puan >= sinir:
            sayac += 1

    return sayac


# ⭐ Bonus – Ortalama Puanı Hesapla
# Oyuncuların ortalama puanını hesaplayan ayrı bir fonksiyon oluştur.
def ortalama_hesapla(puanlar):
    if len(puanlar) == 0:
        return 0

    # toplam = 0
    # for x in puanlar:
    #     toplam += puanlar[x]
    # return puanlar / len(puanlar)
    return sum(puanlar) / len(puanlar)



puanlar = [45,80,85,65,95,75,45,55,65]

sonuc = basarili_say(puanlar,70)
print("Başarılı Oyuncu:", sonuc)
print("Ortalama: ", ortalama_hesapla(puanlar))

