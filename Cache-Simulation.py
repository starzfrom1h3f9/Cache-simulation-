import random

BLOCK_SIZE = 16
CACHE_LINES = 64


def simulate_cache(trace, ways, policy):
    num_sets = CACHE_LINES // ways
    cache = [[] for _ in range(num_sets)]

    hits = 0
    misses = 0

    for addr in trace:
        block_num = addr // BLOCK_SIZE
        set_index = block_num % num_sets
        tag = block_num // num_sets

        current_set = cache[set_index]

        if tag in current_set:
            hits += 1
            if policy == "LRU":
                current_set.remove(tag)
                current_set.append(tag)
        else:
            misses += 1
            if len(current_set) == ways:
                if policy == "Random":
                    rand_index = random.randint(0, ways - 1)
                    current_set.pop(rand_index)
                else:
                    current_set.pop(0)

            current_set.append(tag)

    total = hits + misses
    miss_rate = (misses / total) * 100
    return hits, misses, miss_rate


trace_sequential = [i * 4 for i in range(4096)]
trace_small_loop = [i * 4 for i in range(128)] * 20
trace_conflict = [0, 1024, 2048] * 500
trace_big_loop = [i * BLOCK_SIZE for i in range(80)] * 20

trace_hot_cold = []
for _ in range(10000):
    if random.random() < 0.8:
        trace_hot_cold.append(random.randint(0, 31) * BLOCK_SIZE)
    else:
        trace_hot_cold.append(random.randint(32, 999) * BLOCK_SIZE)


traces = {
    "1. Sequential": trace_sequential,
    "2. Small Loop": trace_small_loop,
    "3. Conflict": trace_conflict,
    "4. Big Loop": trace_big_loop,
    "5. Hot/Cold": trace_hot_cold
}

cache_types = [
    ("Direct-Mapped", 1),
    ("4-Way Set-Assoc", 4),
    ("Fully-Associative", CACHE_LINES)
]

policies = ["LRU", "FIFO", "Random"]

for trace_name, trace_data in traces.items():
    print(f"\n--- {trace_name} ({len(trace_data)} accesses) ---")
    print(f"{'Cache Type':<20} | {'Policy':<8} | {'Hits':<6} | {'Misses':<6} | {'Miss Rate'}")
    print("-" * 60)

    for c_name, ways in cache_types:
        for pol in policies:
            hits, misses, miss_rate = simulate_cache(trace_data, ways, pol)
            print(f"{c_name:<20} | {pol:<8} | {hits:<6} | {misses:<6} | {miss_rate:.2f}%")