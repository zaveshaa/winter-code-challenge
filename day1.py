from collections import Counter
import math

with open("input.txt", "r") as f:
    ids = [int(x) for x in f.read().split()]

top_three = Counter(ids).most_common(3)

top_ids = [item[0] for item in top_three]
result = math.prod(top_ids)

print("top ID:", top_ids)
print("res:",result)

