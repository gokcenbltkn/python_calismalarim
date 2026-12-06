A = "abcçdefgğhıijklmnoöprsştuüvyz"
metin = "Bilgisayar mühendisliği öğrencileri Python öğreniyor"
sayac = [0] * 29
for ch in metin.replace("I", "ı").replace("İ", "i").lower():
    i = A.find(ch)
    if i >= 0: sayac[i] += 1
for i, c in enumerate(sayac):
    if c >= 3: print(f"{A[i]}: {'*' * c} {c}")
en = sayac.index(max(sayac))
print(f"Toplam {sum(sayac)} harf · en sık: {A[en]} ({sayac[en]})")


# Önce büyük I ve İ harflerini ı ve i'ye çevirip sonra lower() yapıyorum ki standart lower() yüzünden I harfi i'ye karışmasın.

# 29 harflik sayac listesinde her karakterin yerini ALFABE.find(ch) ile bulup artırıyorum; 3 ve üzeri olanları yıldızla yazdırıp 
# max ve index ile en sık harfi çekiyorum.

