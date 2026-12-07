

for x in range(2030, 0, -1):
    val = 7**170 + 7**100 - x

    zero = 0
    while val > 0:
        dig = val % 7
        if dig == 0:
            zero += 1
        val //= 7

    if zero == 71:
        print(x)
        break
