def main():
    file = open('input.txt', 'r')
    lines = file.readlines()
    file.close()
    counts = {}
    for line in lines:
        n = int(line)
        if n in counts:
            counts[n] = counts[n] + 1
        else:
            counts[n] = 1
    desc = {k: v for k, v in sorted(counts.items(), key=lambda item: -item[1])}
    res = 1
    idx = 0
    for k, _ in desc.items():
        if idx == 3:
            break
        res = res * k
        idx += 1
    print(res)


if __name__ == '__main__':
    main()