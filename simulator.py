def run_simulation(cache, operations):
    """
    Run a sequence of cache operations and return performance statistics.

    Args:
        cache: Cache instance to test
        operations: List of operations, each as tuple (op_type, key, [value])

    Returns:
        tuple: (hits, misses, hit_rate)
    """
    for op in operations:
        if op[0] == "put":
            cache.put(op[1], op[2])
        else:
            cache.get(op[1])

    total = cache.hits + cache.misses
    hit_rate = cache.hits / total if total > 0 else 0

    return cache.hits, cache.misses, hit_rate