# main.py

import matplotlib.pyplot as plt
from simulator import run_simulation


def experiment():
    cache_sizes = [16, 32, 64, 128, 256]

    l1_hit_rates = []
    l2_hit_rates = []

    for size in cache_sizes:
        l1_stats, l2_stats = run_simulation(cache_size=size)

        l1_hit_rates.append(l1_stats['hit_rate'])
        l2_hit_rates.append(l2_stats['hit_rate'])

        print(f"\nCache Size: {size}")
        print(f"L1 Hit Rate: {l1_stats['hit_rate']:.4f}")
        print(f"L2 Hit Rate: {l2_stats['hit_rate']:.4f}")

    # Plot
    plt.figure()
    plt.plot(cache_sizes, l1_hit_rates, marker='o', label='L1 Hit Rate')
    plt.plot(cache_sizes, l2_hit_rates, marker='s', label='L2 Hit Rate')

    plt.xlabel("Cache Size")
    plt.ylabel("Hit Rate")
    plt.title("Cache Size vs Hit Rate")
    plt.legend()
    plt.grid()

    plt.show()


if __name__ == "__main__":
    experiment()