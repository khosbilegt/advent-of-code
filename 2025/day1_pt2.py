with open('part1.txt', 'r') as file:
    current_dial = 50
    match_count = 0
    for line in file:
        direction = line[0]
        distance = int(line[1:])
        print("Found direction: ", direction, " and distance: ", distance)
        if direction == 'R':
            for i in range(distance):
                current_dial += 1
                if current_dial > 99:
                    current_dial = current_dial - 100
                if current_dial == 0:
                    match_count += 1
            pass
        else:
            for i in range(distance):
                current_dial -= 1
                if current_dial < 0:
                    current_dial = 100 + current_dial
                if current_dial == 0:
                    match_count += 1
            pass
    print("Match count: ", match_count)
    pass