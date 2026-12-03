def day_1():
    f = open('input.txt', 'r')
    sor = f.readlines()
    d = {}
    szamok = []

    for i in sor:
        j = int(i.strip())
        szamok.append(j)

    for szam in szamok:
        if szam in d:
            d[szam] += 1
        else:
            d[szam] = 1

    b = sorted(d.items(), key=lambda p : p[1], reverse=True)

    result = b[0][0] * b[1][0] * b[2][0] 

    print(result) #99912526

day_1()