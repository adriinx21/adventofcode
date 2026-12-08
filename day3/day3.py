def day3():
    sorok = []
    negyzetek = 0

    with open('input.txt', 'r') as f:
        for sor in f.readlines():
            s = sor.strip()
            sorok.append(list(s))

    magassag = len(sorok)
    szelesseg = len(sorok[0])

    for sor in range(magassag):
        for oszlop in range(szelesseg):
            if sorok[sor][oszlop] != '#':
                continue

            for d in range(1, magassag):
                if sor + d >= magassag or oszlop + d >= szelesseg:
                    break

                if (sorok[sor][oszlop + d] == '#' and sorok[sor + d][oszlop] == '#' and sorok[sor + d][oszlop + d] == '#'):
                    negyzetek += 1

    print(negyzetek) #400

day3()