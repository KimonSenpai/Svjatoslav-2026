

dig = [str(i) for i in range(10)] + [chr(i) for i in range(ord('A'), ord('Z') + 1)]
print(dig)
for x in range(0, 22):
    val = int(f'27{dig[x]}98876', base=22) \
        + int(f'26{dig[x]}51', base=22) \
        + int(f'711{dig[x]}5', base=22)

    if val % 21 == 0:
        print(val // 21)
        break

for x in range(0, 22):
    val = int(f'27{0}98876', base=22) + x*22**5\
        + int(f'26{0}51', base=22) + x*22**2\
        + int(f'711{0}5', base=22) + x*22**1

    if val % 21 == 0:
        print(val // 21)
        break