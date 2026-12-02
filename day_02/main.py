from pathlib import Path
from pprint import pprint

SCRIPT_PATH = Path(__file__).parent

def get_distance(cur_pos, new_pos):
    if new_pos > cur_pos:
        distance = (new_pos - cur_pos)
    elif new_pos == cur_pos:
        distance = 6
    else:
        distance = (6 - cur_pos + new_pos)
    return distance

data = None
with open(SCRIPT_PATH / "input.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        data = line.strip()
pattern = ['r','o','y','g','b','v']

# part 1
distance = 0
cur_pos = 0
for instr in data:
    next_idx = pattern.index(instr)
    distance += get_distance(cur_pos, next_idx)
    cur_pos = next_idx
pprint(distance)

# Part 2
instr_counts = {}
available_instr = set()
for instr in data:
    instr_counts[instr] = instr_counts.get(instr, 0) + 1
    available_instr.add(instr)

distance = 0
cur_pos = 0
while len(available_instr) != 0:
    max_dist = 0
    next_best_instr = ""
    next_best_idx = 0
    for instr in available_instr:
        next_idx = pattern.index(instr)
        candidate = get_distance(cur_pos, next_idx)
        if candidate > max_dist:
            max_dist = candidate
            next_best_instr = instr
            next_best_idx = next_idx

    instr_counts[next_best_instr] = instr_counts[next_best_instr] - 1
    if instr_counts[next_best_instr] == 0:
        available_instr.remove(next_best_instr)

    distance += max_dist
    cur_pos = next_best_idx
pprint(distance)
