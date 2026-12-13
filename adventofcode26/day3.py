import sys

def main():
    grid = [line.strip() for line in sys.stdin if line.strip()]
    if not grid:
        return

    rows = len(grid)
    cols = len(grid[0])
    squares = 0

    for r in range(rows):
        trees_in_row = [c for c in range(cols) if grid[r][c] == '#']
        num_trees = len(trees_in_row)

        for i in range(num_trees):
            c1 = trees_in_row[i]
            for j in range(i + 1, num_trees):
                c2 = trees_in_row[j]
                side = c2 - c1

                if r + side >= rows:
                    break

                if grid[r + side][c1] == '#' and grid[r + side][c2] == '#':
                    squares += 1

    print(squares)

if __name__ == '__main__':
    main()

