n = int(input())
for i in range(n):
    s = input()
    x = s.split()
    a = int(x[0])
    b = int(x[1])
    c = (a**2 + b**2) ** 0.5
    c = int(c)
    print(c)