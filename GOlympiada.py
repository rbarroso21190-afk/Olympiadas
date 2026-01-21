n = int(input())
for _ in range(n):
    m , n = map(int, input().split())
    tiempo = []
    for i in range(m):
        s = 0
        for x in map(int, input().split()):
            s += x
        tiempo.append(s, i)

    tiempo.sort()

    penalizacion = [0] * m
    k, i = 0, 0

    while i < len(tiempo):
        j = i
        while j < len(tiempo) and tiempo[j][0] == tiempo[i][0]:
            penalizacion[tiempo[j][1]] = k
            j += 1
        for p in range(i, j):
            t, est = tiempo[p]
            penalizacion[est] += k * n
        
        k += (j -1)
        i = j
    
    print(' '.join(map(str, penalizacion)))

