"""Compare the executable against explicit vertex removal, then stress it."""
import random
import subprocess
import sys

executable = sys.argv[1] if len(sys.argv) > 1 else "./code"


def run(n, k, edges):
    data = f"{n} {k}\n" + "".join(f"{a} {b}\n" for a, b in edges)
    return subprocess.check_output([executable], input=data, text=True, timeout=5).strip()


def brute(n, k, edges):
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    answer = []
    for removed in range(n, 0, -1):
        seen = {removed}
        largest = 0
        for start in range(1, n + 1):
            if start in seen:
                continue
            seen.add(start)
            stack = [start]
            size = 0
            while stack:
                u = stack.pop()
                size += 1
                for v in graph[u]:
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
            largest = max(largest, size)
        if largest <= k:
            answer.append(str(removed))
    return " ".join(answer) or "None"


sample = [(1, 7), (4, 7), (6, 1), (8, 4), (9, 4), (5, 6), (2, 1), (3, 1), (10, 8)]
assert run(10, 5, sample) == "7 1"
rng = random.Random(106)
for _ in range(500):
    n = rng.randint(3, 40)
    labels = list(range(1, n + 1))
    rng.shuffle(labels)
    edges = [(labels[i], labels[rng.randrange(i)]) for i in range(1, n)]
    rng.shuffle(edges)
    k = rng.randint(2, n - 1)
    assert run(n, k, edges) == brute(n, k, edges), (n, k, edges)

n = 100000
chain = [(i, i + 1) for i in range(1, n)]
assert run(n, n // 2, chain) == "50001 50000"
assert run(n, 2, chain) == "None"
star = [(1, i) for i in range(2, n + 1)]
assert run(n, 2, star) == "1"
assert run(n, n - 1, star) == " ".join(map(str, range(n, 0, -1)))
print("Passed sample, 500 randomized comparisons, and 4 maximum-size cases.")
