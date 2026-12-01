from pathlib import Path
from pprint import pprint
import heapq

SCRIPT_PATH = Path(__file__).parent

data = []
with open(SCRIPT_PATH / "input.txt", 'r') as f:
    lines = f.readlines()
    for line in lines:
        data.append(line.strip())

counter = {}
for id in data:
    counter[id] = counter.get(id, 0) + 1

h = []
for k,v in counter.items():
    heapq.heappush(h, (v, k))

# Part 1
top_three = heapq.nlargest(3, h)
total = 1
for item in top_three:
    total *= int(item[1])
pprint(total)

# Part 2
bot_three = heapq.nsmallest(3, h)
total = 1
for item in bot_three:
    total *= int(item[1])
pprint(total)
