
def f(n):
    if n < 2: #база рекурсии (нерекурсивная ветка)
        return 1
    return n * f(n - 1)
'''
f(5) => 5*f(4)
'''

print(f(5))