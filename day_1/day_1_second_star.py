def main():
    lst_rotations = []
    current_dial = 50
    count = 0

    print(f"start_dial {current_dial}")
    with open('day_1_puzzle_input.txt', 'r') as file:
        for line in file:
            lst_rotations.append(line.strip())
    
    for rotation in lst_rotations:
        direction = rotation[0]
        digits = rotation[1:]
        extra_clicks = 0
        if len(digits) > 2:
            digits = rotation[-2:]
            extra_clicks = rotation[1:-2]
            # print(f"rotation {rotation}")
            # print(f"extra_clicks: {extra_clicks}")
        num = int(digits)
        extra_clicks = int(extra_clicks)
        # print(f"----extra_clicks: {extra_clicks}")
        # print(f"current_dial {current_dial}")
        # print(f"{direction}: {num}")
        current_dial, count = move_rotation(current_dial, direction, num, count + extra_clicks)
        # print(f"count: {count}")

    print(f"total count: {count}")

def move_rotation(current_dial, direction, num, count):
    sum_number = 1
    if current_dial == 0: 
        sum_number = 0

    if direction == 'L':
        current_dial -= num
    elif direction == 'R':
        current_dial += num

    if current_dial > 99:
        current_dial = current_dial - 100
        count += sum_number
    elif current_dial < 0:
        current_dial = 100 + current_dial
        count += sum_number
    elif current_dial == 0:
        count += 1
    

    return current_dial, count


if __name__ == "__main__":
    main()
