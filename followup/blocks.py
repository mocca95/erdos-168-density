"""Exploratory counts for the two-by-two obstruction. No asymptotic claim."""
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from experiments import true_order

grid = true_order(210, 130)
positions = ((0, 0), (1, 0), (0, 1), (1, 1))
counts = Counter(tuple(grid[a+i, b+j] for i, j in positions)
                 for a in range(5, 210) for b in range(4, 130))
for block, n in sorted(counts.items()):
    print(block, n)
print("total", sum(counts.values()))
