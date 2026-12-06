# Ad Soyad: Elif Gökçen Beltekin
# Numara:20253005007
# Tarih: 06.12.2026
# Açıklama: Not istatistiklerini ve ortalamanın üstündeki notları hesaplar.


def ortalama_bul(notlar):
    # Notların ortalamasını döner
    return sum(notlar) / len(notlar)


def medyan_bul(notlar):
    # Orijinal listeyi bozmadan medyanı bulur
    s = sorted(notlar)
    n = len(s)
    if n % 2 == 1:
        return float(s[n // 2])
    return (s[n // 2 - 1] + s[n // 2]) / 2


def mod_bul(notlar):
    # En çok tekrar eden notu count ile bulur
    en_iyi = notlar[0]
    for x in notlar:
        if notlar.count(x) > notlar.count(en_iyi):
            en_iyi = x
    return en_iyi


def aralik_bul(notlar):
    # En büyük ile en küçük farkını döner
    return max(notlar) - min(notlar)


notlar = [int(t) for t in input().split()]
ort = ortalama_bul(notlar)
med = medyan_bul(notlar)
mod = mod_bul(notlar)
aralik = aralik_bul(notlar)
ust = [x for x in notlar if x > ort]

print(f"n={len(notlar)} ortalama={ort:.2f} medyan={med} mod={mod}")
print("Ortalamanın üstü:", ust)
print(f"aralık={aralik}")

# ortalama_bul toplamı eleman sayısına bölüyor, medyan_bul sorted(notlar) ile kopya alıp tek veya çift eleman durumuna göre 
# ortayı buluyor.

# mod_bul count() ile en çok tekrar eden değeri seçiyor, aralik_bul max - min yapıyor;
# ortalamanın üstündekileri de liste kavrama ([x for x in notlar if x > ort]) ile ayırıyorum.