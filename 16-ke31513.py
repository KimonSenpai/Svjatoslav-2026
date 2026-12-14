import sys
sys.setrecursionlimit(4000)

def f(n):
    if n == 1:
        return 1
    return n*f(n - 1)

val = (f(3038) + 5*f(3037)) // f(3036)
print(val)