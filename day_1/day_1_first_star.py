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
        if len(digits) > 2:
            digits = rotation[-2:]
        num = int(digits)
        # print(f"{direction}: {num}")
        current_dial = move_rotation(current_dial, direction, num)
        # print(f"current_dial {current_dial}")

        if current_dial == 0:
            count += 1

    print(f"count: {count}")

def move_rotation(current_dial, direction, num):
    if direction == 'L':
        current_dial -= num
    elif direction == 'R':
        current_dial += num

    if current_dial > 99:
        current_dial = current_dial - 100
    elif current_dial < 0:
        current_dial = 100 + current_dial

    return current_dial


if __name__ == "__main__":
    main()
