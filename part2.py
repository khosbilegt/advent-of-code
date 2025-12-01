with open('part1.txt', 'r') as file:
    current_dial = 50
    match_count = 0
    for line in file:
        direction = line[0]
        distance = int(line[1:])
        print("Found direction: ", direction, " and distance: ", distance)
        for i in range(distance):
            if direction == 'R':
                current_dial += 1
                if current_dial > 99:
                    print("Dial before normalization: ", current_dial)
                    current_dial = current_dial - 100
                    print("Dial normalized to: ", current_dial)
                    match_count += 1
            else:
                current_dial -= 1
                if current_dial < 0:
                    print("Dial before normalization: ", current_dial)
                    current_dial = 100 + current_dial
                    print("Dial normalized to: ", current_dial)
                    match_count += 1
            pass
        print("Dial is at: ", current_dial)
    print("Match count: ", match_count)
    pass