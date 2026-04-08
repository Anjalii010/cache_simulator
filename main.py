from lru_cache import LRUCache
from lfu_cache import LFUCache
from fifo_cache import FIFOCache
from simulator import run_simulation

def compare_caches(operations, capacity):
    """
    Compare performance of different cache algorithms on given operations.

    Args:
        operations: List of cache operations to perform
        capacity: Cache capacity for all algorithms
    """
    lru = LRUCache(capacity)
    lfu = LFUCache(capacity)
    fifo = FIFOCache(capacity)

    lru_h, lru_m, lru_r = run_simulation(lru, operations)
    lfu_h, lfu_m, lfu_r = run_simulation(lfu, operations)
    fifo_h, fifo_m, fifo_r = run_simulation(fifo, operations)

    print("\n=== Performance Comparison ===")
    print(f"LRU  → Hits: {lru_h}, Misses: {lru_m}, Hit Rate: {lru_r:.2f}")
    print(f"LFU  → Hits: {lfu_h}, Misses: {lfu_m}, Hit Rate: {lfu_r:.2f}")
    print(f"FIFO → Hits: {fifo_h}, Misses: {fifo_m}, Hit Rate: {fifo_r:.2f}")


if __name__ == "__main__":

    capacity = 2

    # Test Case 1:Balanced
    ops1 = [
        ("put", 1, 10), ("put", 2, 20),
        ("get", 1), ("put", 3, 30),
        ("get", 2), ("put", 4, 40),
        ("get", 1), ("get", 3), ("get", 4),
    ]

    # Test Case 2:Frequency heavy
    ops2 = [
        ("put", 1, 10), ("put", 2, 20),
        ("get", 1), ("get", 1), ("get", 1),
        ("put", 3, 30), ("get", 2),
    ]

    print("\n--- Test Case 1 ---")
    compare_caches(ops1, capacity)

    print("\n--- Test Case 2 ---")
    compare_caches(ops2, capacity)