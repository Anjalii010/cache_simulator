class Cache:
    """
    Abstract base class for cache implementations.

    Defines the interface that all cache replacement algorithms must implement.
    Tracks hits and misses for performance analysis.
    """

    def __init__(self):
        self.hits = 0
        self.misses = 0

    def get(self, key):
        """
        Retrieve a value from the cache.

        Args:
            key: The key to look up

        Returns:
            The value if found, -1 if not found
        """
        raise NotImplementedError

    def put(self, key, value):
        """
        Store a key-value pair in the cache.

        Args:
            key: The key to store
            value: The value to store
        """
        raise NotImplementedError

    def display(self):
        """
        Display the current state of the cache.
        """
        raise NotImplementedError

    def stats(self):
        """
        Display cache statistics (hits, misses).
        """
        raise NotImplementedError