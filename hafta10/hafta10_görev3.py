import random

def lineer_ara(l, h):
    for i, x in enumerate(l):
        if x == h: return i, i + 1
    return -1, len(l)

def ikili_ara(l, h):
    a, b, adim = 0, len(l) - 1, 0
    while a <= b:
        adim += 1; m = (a + b) // 2
        if l[m] == h: return m, adim
        if l[m] < h: a = m + 1
        else: b = m - 1
    return -1, adim

random.seed(2026)
L = sorted(random.sample(range(1, 1_000_001), 100_000))
H = L[::5000]                                   # 20 eleman
print("Ortalama adım (20 arama) → doğrusal:", sum(lineer_ara(L, h)[1] for h in H) / 20,
      "ikili:", sum(ikili_ara(L, h)[1] for h in H) / 20)
print("Olmayan eleman (-5) → doğrusal:", lineer_ara(L, -5)[1], "ikili:", ikili_ara(L, -5)[1])
# Yorum: Doğrusal arama O(n), ikili arama her adımda aralığı yarıladığı için O(log n);
# 100.000 elemanda ~16 adım yeter, ama liste sıralı olmalı.

# lineer_ara baştan sona her baktığı eleman için adim sayacını 1 artırıyor; ikili_ara ise sol ve sag sınırları 
# daraltarak ortadan bölüyor.

# random.seed(2026) sabitlendiği için 100.000 elemanlı sıralı listede 20 aramanın ortalaması ve 
# -5 için adım sayıları her çalıştırmada aynı çıkıyor; ikili arama aralığı yarıya böldüğü için çok daha az adım atıyor.

