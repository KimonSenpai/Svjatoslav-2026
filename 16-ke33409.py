import sys
from functools import lru_cache
sys.setrecursionlimit(5000)


@lru_cache(None)
def f(n):
    if n <= 2:
        return 2
    return f(n - 1) + f(n - 2) + (-1)**(n % 2) * n

for i in range(1, 2050):
    f(i)

print(f(2034) - f(2033) - f(2031) - f(2030))

# 10**6 - 10**7 оп/с