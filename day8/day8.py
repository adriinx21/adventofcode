def day8():
    l = []
    seed = ''
    pwl = 0
    pws = 0
    
    with open('input.txt', 'r') as f:
        for sor in f.readlines():
            l.append(sor.strip().split())
            
    extended_seed = ''
    extended_seed_length = len(seed)

    for sor in l:
        if sor[0] == "Seed:":
            seed = sor[1]
        else:
            if sor[1] == "start:":
                pws = int(sor[2])
            else:
                pwl = int(sor[2])

    extended_seed += seed

    print(seed)
    print(pws)
    print(pwl)
    ####

    i = 0

    while len(extended_seed) < pws - 1 + pwl:
        extended_seed += extended_seed[i:2*i + 1][::-1]
        i += 1

    password = extended_seed[pws - 1 : pws - 1 + pwl]

    print(extended_seed)
    print(password)

day8()
