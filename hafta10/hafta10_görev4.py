
# Açıklama: Kabarcık ve seçmeli sıralama karşılaştırma ve takas sayıları.


def kabarcik(liste):
    # Komşu takaslı kabarcık sıralaması
    kars = 0
    takas = 0
    n = len(liste)
    for i in range(n - 1):
        degisti = False
        for j in range(n - 1 - i):
            kars += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                degisti = True
        if not degisti:
            break
    return (kars, takas)

def secmeli(liste):
    # Seçmeli sıralama (farklı indekslerde takas)
    kars = 0
    takas = 0
    n = len(liste)
    for i in range(n - 1):
        en_kucuk = i
        for j in range(i + 1, n):
            kars += 1
            if liste[j] < liste[en_kucuk]:
                en_kucuk = j
        if en_kucuk != i:
            liste[i], liste[en_kucuk] = liste[en_kucuk], liste[i]
            takas += 1
    return (kars, takas)

listeler = [
    [5, 2, 9, 1, 7, 3],
    [1, 2, 3, 4, 5, 6],
    [6, 5, 4, 3, 2, 1],
]

print("Liste                   Kabarcık (karş., takas)  Seçmeli (karş., takas)")
for lst in listeler:
    k_res = kabarcik(lst[:])
    s_res = secmeli(lst[:])
    print(f"{str(lst):<23} {str(k_res):<24} {s_res}")

# kabarcik komşu iki elemanı kıyaslayıp yer değiştiriyor; bir turda hiç takas olmazsa (not degisti) erken duruyor.

# secmeli kalan kısımdaki en küçük elemanın indeksini bulup gerçekten farklıysa (en_kucuk != i) takas ediyor; tabloyu basarken 
# lst[:] ile kopya gönderdiğim için orijinal listeler bozulmuyor.