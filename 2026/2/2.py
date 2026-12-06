char_to_pos = {
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
    'r': 6
}

def main():
    file = open('input.txt', 'r')
    line = file.read()
    file.close()
    res = 0
    pos = 0
    instructions = sorted(line, key=lambda c: -char_to_pos[c])
    for char in instructions:
        next_pos = char_to_pos[char]
        dist = next_pos - pos
        if dist <= 0:
            dist = dist + 6
        res += dist
        pos = next_pos
    print(res)


if __name__ == '__main__':
    main()