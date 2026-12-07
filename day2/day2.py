def day_2():
    with open('input.txt', 'r') as f:
        w  = ''

        for i in f:
            w = i.strip()
    
    gps = list(w) # grbobrggvborbbogboovoovbovrrobgovg ...
    road = list("roygbv" * 1100)    
    distance = 0
    position = 0

    for instruction in gps:
        for i in range(len(road)):
            distance += 1
            position += 1

            if road[position] == instruction:
                break

    print(distance) # 3701

    # part 2
    # r r   v v   b b   g g   y y   o o
    # 6+6 + 5+6 + 5+6 + 5+6 + 5+6 + 5+6

    result = (len(gps) * 6) - 5
    print(result)

day_2()
    