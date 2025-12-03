# Lazy brute force solution for part A
def get_max_volt_for_two_digits(digits):
    max_volt = 0
    for i in range(len(digits)):
        for j in range(i+1, len(digits)):
            two_digit = digits[i] * 10 + digits[j]
            if two_digit > max_volt:
                max_volt = two_digit
    return max_volt

# A bit more novel solution for part B
def get_max_volt_for_twelve_digits(digits):
    if len(digits) < 12:
        return 0
    
    n = len(digits)
    to_remove = n - 12
    stack = []
    
    for digit in digits:
        while to_remove > 0 and stack and stack[-1] < digit:
            stack.pop()
            to_remove -= 1
        stack.append(digit)
    
    while to_remove > 0:
        stack.pop()
        to_remove -= 1
    
    return sum(stack[i] * (10 ** (11 - i)) for i in range(12))

with open('day3.txt', 'r') as file:
    total_sum = 0
    lines = file.readlines()
    current_line = 0
    for line in lines:
        digits = [int(digit) for digit in line.strip()]
        print("Checking digits: ", digits)
        # max_volt = get_max_volt_for_two_digits(digits) # -> Part A solution
        max_volt = get_max_volt_for_twelve_digits(digits) # -> Part B solution
        current_line += 1
        print("Current progress: ", current_line / len(lines) * 100, "%")
        total_sum += max_volt
        print("Max voltage: ", max_volt, " for array: ", digits)
    print(total_sum)