with open('part1.txt', 'r') as file:
    current_dial = 50
    match_count = 0
    total_ops = 0
    for line in file:
        total_ops += 1
        direction = line[0]
        distance = int(line[1:])
        if distance > 100:
            distance = distance % 100
        print("Found direction: ", direction, " and distance: ", distance)
        if direction == 'R':
            current_dial += distance
            print("Dial is at: ", current_dial)
            if current_dial >= 99:
                current_dial = current_dial - 100
                print("Dial normalized to: ", current_dial)
            if current_dial == 0 or current_dial == 100:
                match_count += 1
            pass
        else:
            current_dial -= distance
            print("Dial is at: ", current_dial)
            if current_dial <= 0:
                current_dial = 100 + current_dial
                print("Dial normalized to: ", current_dial)
            if current_dial == 0 or current_dial == 100:
                match_count += 1
            pass
        pass
    print("Total operations: ", total_ops)
    print("Match count: ", match_count)
    pass