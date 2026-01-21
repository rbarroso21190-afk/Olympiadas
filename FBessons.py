def calc_pes(t, lista):
    i, j = 0, t - 1
    pvan, ppau, pmax = 0, 0, 0
    while i<=j+1:
        if pvan<ppau:
            pvan+=lista[i]
            i+=1
        elif pvan>ppau:
            ppau+=lista[j]
            j-=1
        else:
            pmax=pvan
            pvan+=lista[i]
            i+=1
    return pmax

n = int(input())
for _ in range(n):
    np = int(input())
    lp = list(map(int, input().split()))
    pm = calc_pes(np, lp)
    print(pm)