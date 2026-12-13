import sys

def main():
    grid = [line.strip() for line in sys.stdin if line.strip()]
    if not grid:
        return

    trees = {
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == '#'
    }

    tree_list = list(trees)
    n = len(tree_list)
    count = 0

    for i in range(n):
        r1, c1 = tree_list[i]
        for j in range(n):
            if i == j:
                continue
            r2, c2 = tree_list[j]
            dr = r2 - r1
            dc = c2 - c1

            if (r2 - dc, c2 + dr) in trees and (r1 - dc, c1 + dr) in trees:
                count += 1

    print(count // 4)

if __name__ == '__main__':
    main()

