
with open('17_31514.txt', 'r') as f:
    mas = [int(line) for line in f]

mn = min(mas)
ans = [] 

sto = [v for v in mas if v%100 == 0]
for a, b in zip(mas, mas[1:]):
    if a % 33 == mn or b % 33 == mn:
        ans.append(a + b)

print(len(ans), max(ans))