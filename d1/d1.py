from collections import Counter
import math

with open("d1/d1_testinputs.txt", "r", encoding="utf-8") as f:
    all_inputs = [line.strip() for line in f if line.strip()]

# print(all_inputs)
x = 3
most_common_values = [item for item, count in Counter(all_inputs).most_common(x)]
print(most_common_values)

t = math.prod(int(val) for val in most_common_values)
print(t)