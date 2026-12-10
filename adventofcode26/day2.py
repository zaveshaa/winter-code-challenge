# r = 0, r = 1, y = 2, g = 3, b = 4, v = 5

import sys

def main():
    colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    program = sys.stdin.read().strip()

    curr = 0
    total_distance = 0

    for ch in program:
        if ch not in colors:
            continue
        nxt = colors[ch]
        step = (nxt - curr) % 6
        if step == 0:
            step = 6
        total_distance += step
        curr = nxt

    print(total_distance)

if __name__ == '__main__':
    main()

