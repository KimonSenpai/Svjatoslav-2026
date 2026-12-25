with open('17_23276.txt', 'r') as f:
    mas = [int(line) for line in f]
ans = []
d = 0
d = max(j for j in mas if abs(j) % 100 == 25)

for a, b, c in zip(mas, mas[1:], mas[2:]):
    k1 = 1000 <= abs(a) < 10000
    k2 = 1000 <= abs(b) < 10000
    k3 = 1000 <= abs(c) < 10000
    if k1 + k2 + k3 <= 2:
        if d >= a + b + c:
            ans.append(a + b + c)
print(len(ans), max(ans))