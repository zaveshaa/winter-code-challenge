import sys
from bisect import bisect_right


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    q = int(data[1])

    a = [int(item) for item in data[2 : n + 2]]
    a.sort()

    pref = [0] * (n + 1)
    for i in range(n):
        pref[i + 1] = pref[i] + a[i]

    answers = []
    pos = n + 2

    for _ in range(q):
        k = int(data[pos])
        x = int(data[pos + 1])
        pos += 2

        valid_count = bisect_right(a, x)

        if valid_count < k:
            answers.append("-1")
        else:
            sum_k = pref[valid_count] - pref[valid_count - k]
            swaps = k * x - sum_k
            answers.append(str(swaps))

    sys.stdout.write("\n".join(answers) + "\n")


if __name__ == '__main__':
    main()

