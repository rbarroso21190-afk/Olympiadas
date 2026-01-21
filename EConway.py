for _ in range(int(input())):
    F, C = map(int, input().split())
    T = [input() for _ in range(F)]   
    for r in range(F):
        fila = ""
        for c in range(C):
            vecinos = 0
            for i in range(max(0, r-1), min(F, r+2)):
                for j in range(max(0, c-1), min(C, c+2)):
                    if T[i][j] == '#': vecinos += 1
            if T[r][c] == '#': vecinos -= 1
            fila += '#' if vecinos == 3 or (vecinos == 2 and T[r][c] == '#') else '.'
        print(fila)