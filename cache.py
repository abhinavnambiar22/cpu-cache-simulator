# cache.py

class CacheLine:
    def __init__(self):
        self.valid = False
        self.tag = None
        self.last_used = 0  # for LRU


class Cache:
    def __init__(self, cache_size=64, block_size=4, associativity=1):
        self.cache_size = cache_size
        self.block_size = block_size
        self.associativity = associativity

        self.num_blocks = cache_size // block_size
        self.num_sets = self.num_blocks // associativity

        # Initialize cache sets
        self.cache = [
            [CacheLine() for _ in range(associativity)]
            for _ in range(self.num_sets)
        ]

        self.time = 0
        self.hits = 0
        self.misses = 0

    def access(self, address):
        self.time += 1

        block_addr = address // self.block_size
        index = block_addr % self.num_sets
        tag = block_addr // self.num_sets

        cache_set = self.cache[index]

        # Check hit
        for line in cache_set:
            if line.valid and line.tag == tag:
                self.hits += 1
                line.last_used = self.time
                return True

        # Miss → replace using LRU
        self.misses += 1
        lru_line = min(cache_set, key=lambda x: x.last_used if x.valid else -1)

        lru_line.valid = True
        lru_line.tag = tag
        lru_line.last_used = self.time

        return False

    def stats(self):
        total = self.hits + self.misses
        hit_rate = self.hits / total if total > 0 else 0
        miss_rate = self.misses / total if total > 0 else 0

        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "miss_rate": miss_rate
        }