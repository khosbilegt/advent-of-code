import textwrap

def is_invalid_id(number, limit_pattern_count):
    number_str = str(number)
    for i in range(2, len(number_str) + 1):
        part_len = int(len(number_str) / i)
        parts = textwrap.wrap(number_str, part_len)
        check_map = {}
        for part in parts:
            if part in check_map:
                check_map[part] += 1
            else:
                check_map[part] = 1
        for key, value in check_map.items():
            if value * len(key) == len(number_str):
                if limit_pattern_count is None:
                    print("Found invalid ID: ", number, " with part: ", key, " repeating ", value, " times", " and part length: ", part_len)
                    return True
                elif value == limit_pattern_count:
                    print("Found invalid ID: ", number, " with part: ", key, " repeating ", value, " times", " and part length: ", part_len)
                    return True
    return False

def count_total_numbers(start, end):
    return end - start + 1

with open('day2.txt', 'r') as file:
    limit_pattern_count = None # Put 2 for part 1, None for part 2
    parts = file.read().split(',')
    invalids = []
    total_numbers = 0
    for part in parts:
        start = int(part.split('-')[0])
        end = int(part.split('-')[1])
        total_numbers = total_numbers + count_total_numbers(start, end)
        print("Total numbers: ", total_numbers)
    numbers_done = 0
    for part in parts:
        start = int(part.split('-')[0])
        end = int(part.split('-')[1])
        print("Checking range ", start, " to ", end)
        for i in range(start, end + 1):
            if is_invalid_id(i, limit_pattern_count):
                invalids.append(i)
        numbers_done = numbers_done + count_total_numbers(start, end)
        progress_percentage = (numbers_done) / total_numbers * 100
        print("Progress: ", progress_percentage, "%")
    print("Invalid IDs: ", invalids)
    sum = 0
    for invalid in invalids:
        sum += invalid
    print("Sum of invalid IDs: ", sum)
    pass