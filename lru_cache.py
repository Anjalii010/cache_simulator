from collections import OrderedDict
from cache import Cache

class LRUCache(Cache):
    """
    Least Recently Used (LRU) cache implementation.

    Evicts the least recently accessed item when the cache reaches capacity.
    Uses OrderedDict to maintain access order efficiently.
    """

    def __init__(self, capacity):
        """
        Initialize LRU cache with given capacity.

        Args:
            capacity (int): Maximum number of items the cache can hold
        """
        super().__init__()
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        """
        Retrieve a value from the cache and update access order.

        Args:
            key: The key to look up

        Returns:
            The value if found (and moves to most recent), -1 if not found
        """
        if key not in self.cache:
            self.misses += 1
            return -1

        self.hits += 1
        value = self.cache.pop(key)
        self.cache[key] = value  # move to most recent
        return value

    def put(self, key, value):
        """
        Store a key-value pair in the cache.

        If key exists, updates it and moves to most recent.
        If cache is full, evicts least recently used item.

        Args:
            key: The key to store
            value: The value to store
        """
        if key in self.cache:
            self.cache.pop(key)

        elif len(self.cache) == self.capacity:
            self.cache.popitem(last=False)  # remove least recent

        self.cache[key] = value

    def display(self):
        """Display the current state of the LRU cache."""
        print("LRU State:", dict(self.cache))

    def stats(self):
        """Display LRU cache statistics."""
        print(f"Hits: {self.hits}, Misses: {self.misses}")