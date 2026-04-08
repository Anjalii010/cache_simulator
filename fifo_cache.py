from collections import deque
from cache import Cache

class FIFOCache(Cache):
    """
    First In, First Out (FIFO) cache implementation.

    Evicts the oldest item when the cache reaches capacity.
    Simple and predictable replacement policy.
    """

    def __init__(self, capacity):
        """
        Initialize FIFO cache with given capacity.

        Args:
            capacity (int): Maximum number of items the cache can hold
        """
        super().__init__()
        self.capacity = capacity
        self.queue = deque()
        self.cache = {}

    def get(self, key):
        """
        Retrieve a value from the cache.

        Args:
            key: The key to look up

        Returns:
            The value if found, -1 if not found
        """
        if key not in self.cache:
            self.misses += 1
            return -1

        self.hits += 1
        return self.cache[key]

    def put(self, key, value):
        """
        Store a key-value pair in the cache.

        If cache is full, evicts the oldest item.

        Args:
            key: The key to store
            value: The value to store
        """
        if key in self.cache:
            self.cache[key] = value
            return

        if len(self.cache) == self.capacity:
            old = self.queue.popleft()
            del self.cache[old]

        self.cache[key] = value
        self.queue.append(key)

    def display(self):
        """Display the current state of the FIFO cache."""
        print("FIFO State:", self.cache)

    def stats(self):
        """Display FIFO cache statistics."""
        print(f"Hits: {self.hits}, Misses: {self.misses}")