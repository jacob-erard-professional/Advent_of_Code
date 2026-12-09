from collections import Counter
import math

with open("input.txt", encoding="utf-8") as file:
    word_counts = Counter(file.read().lower().split())

print(math.prod(int(x[0]) for x in word_counts.least_common()[-3:]))