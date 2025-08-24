a1 = 2
r = 3
an = 2

while an + r <= 100:
    an += r

n = ((an - a1) // r) + 1
soma = (a1 + an) * n // 2

print("A soma da PA é:", soma)
