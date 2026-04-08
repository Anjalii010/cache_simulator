from collections import defaultdict, OrderedDict
from cache import Cache

class LFUCache(Cache):
    """
    Least Frequently Used (LFU) cache implementation.

    Evicts the least frequently accessed item when the cache reaches capacity.
    When frequencies are tied, evicts the least recently used item in that frequency.
    """

    def __init__(self, capacity):
        """
        Initialize LFU cache with given capacity.

        Args:
            capacity (int): Maximum number of items the cache can hold
        """
        super().__init__()
        self.capacity = capacity
        self.min_freq = 0
        self.key_to_val_freq = {}
        self.freq_to_keys = defaultdict(OrderedDict)

    def get(self, key):
        """
        Retrieve a value from the cache and update frequency.

        Args:
            key: The key to look up

        Returns:
            The value if found (frequency incremented), -1 if not found
        """
        if key not in self.key_to_val_freq:
            self.misses += 1
            return -1

        self.hits += 1

        value, freq = self.key_to_val_freq[key]

        # Remove from current frequency list
        del self.freq_to_keys[freq][key]

        if not self.freq_to_keys[freq]:
            del self.freq_to_keys[freq]
            if self.min_freq == freq:
                self.min_freq += 1

        # Add to next frequency list
        self.freq_to_keys[freq + 1][key] = None
        self.key_to_val_freq[key] = (value, freq + 1)

        return value

    def put(self, key, value):
        """
        Store a key-value pair in the cache.

        If key exists, updates it and increments frequency.
        If cache is full, evicts least frequently used item.

        Args:
            key: The key to store
            value: The value to store
        """
        if self.capacity == 0:
            return

        if key in self.key_to_val_freq:
            self.key_to_val_freq[key] = (value, self.key_to_val_freq[key][1])
            self.get(key)
            return

        if len(self.key_to_val_freq) == self.capacity:
            lfu_key, _ = self.freq_to_keys[self.min_freq].popitem(last=False)
            del self.key_to_val_freq[lfu_key]

        self.key_to_val_freq[key] = (value, 1)
        self.freq_to_keys[1][key] = None
        self.min_freq = 1

    def display(self):
        """Display the current state of the LFU cache."""
        print("LFU State:", self.key_to_val_freq)

    def stats(self):
        """Display LFU cache statistics."""
        print(f"Hits: {self.hits}, Misses: {self.misses}")