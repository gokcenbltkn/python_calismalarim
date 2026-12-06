p = [True] * 101; p[0] = p[1] = False
for i in range(2, 11):
    if p[i]:
        for k in range(i * i, 101, i): p[k] = False
print([i for i in range(101) if p[i]])   # 25 asal
