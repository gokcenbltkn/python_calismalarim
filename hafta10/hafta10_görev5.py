import random
from math import comb

def kupon():
    s = []
    while len(s) < 6:
        x = random.randint(1, 49)
        if x not in s: s.append(x)
    return sorted(s)

benim = kupon()
print("Kuponum:", benim)
sayac = [0] * 7
for _ in range(10_000):
    c = kupon()
    sayac[sum(1 for x in benim if x in c)] += 1
for k in range(7):
    print(k, sayac[k], round(comb(6, k) * comb(43, 6 - k) / comb(49, 6) * 10_000, 1))

# kupon fonksiyonu randint(1, 49) ile üretip not in kontrolü sayesinde tekrarsız 6 sayı topluyor ve sıralayıp döndürüyor.

# 10.000 çekilişin her birinde kuponumdaki kaç sayının çekilişte olduğunu 
# sayıp sayac[tuttu] listesine işliyor ve beklenen değerlerle yan yana yazdırıyorum.