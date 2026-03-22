# simulator.py

import random
from cache import Cache


def generate_memory_trace(size=2000, max_address=512):
    trace = []
    current = random.randint(0, max_address)

    for _ in range(size):
        if random.random() < 0.7:
            current += random.randint(-2, 2)
        else:
            current = random.randint(0, max_address)

        current = max(0, current)
        trace.append(current)

    return trace


def run_simulation(cache_size=64):
    # L1: smaller, faster
    l1 = Cache(cache_size=cache_size, block_size=4, associativity=2)

    # L2: larger, slower
    l2 = Cache(cache_size=cache_size * 2, block_size=4, associativity=4)

    trace = generate_memory_trace()

    for addr in trace:
        if not l1.access(addr):  # L1 miss
            l2_hit = l2.access(addr)

            # On L2 hit or miss → bring into L1
            l1.access(addr)

    l1_stats = l1.stats()
    l2_stats = l2.stats()

    return l1_stats, l2_stats