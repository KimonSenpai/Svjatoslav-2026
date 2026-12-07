val = 3*3125**8 + 2*625**7 - 4*625**6 + 3*125**5 - 2*25**4 - 2025

ans = 0
while val > 0:
    dig = val % 25
    if dig == 0:
        ans += 1
    val //= 25

print(ans)