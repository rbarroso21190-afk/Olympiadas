n = int(input())
for a in range (n):
    x = list(map(int, input().split()))
    pila = []
    paranormal = False
    for b in x:
        if b == 0:
            continue
        if b > 0:
            pila.append(b)
        else:
            if len(pila) == 0:
                paranormal = True
                break
            if pila[-1] == -b:
                pila.pop()
            else:
                paranormal = True
                break
    if paranormal or len(pila) > 0:
        print("PARANORMAL")
    else:
        print("NORMAL")