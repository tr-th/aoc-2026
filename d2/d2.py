color_map = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

with open("d2/d2_testinputs.txt", "r", encoding="utf-8") as f:
  program = f.read().strip()

perm = [color_map[c] for c in program]

current = 0
dist = 0

for target in perm:
  step_dist = (target - current - 1) % 6 + 1

  dist += step_dist
  current = target

print(dist)