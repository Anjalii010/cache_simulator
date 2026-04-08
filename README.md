# Cache Simulator

A Python implementation of various cache replacement algorithms with performance comparison capabilities.

## Features

- **Multiple Cache Algorithms**: LRU (Least Recently Used), LFU (Least Frequently Used), and FIFO (First In, First Out)
- **Performance Analysis**: Compare hit rates and statistics across different algorithms
- **Configurable Test Cases**: Multiple predefined scenarios to demonstrate algorithm behavior
- **Detailed Statistics**: Track hits, misses, and hit rates for each cache policy

## Algorithms Implemented

### LRU (Least Recently Used)
- Evicts the least recently accessed item when cache is full
- Uses OrderedDict for O(1) operations

### LFU (Least Frequently Used)
- Evicts the least frequently accessed item when cache is full
- Maintains frequency counts and uses efficient data structures

### FIFO (First In, First Out)
- Evicts the oldest item when cache is full
- Simple and predictable replacement policy

## Usage

```bash
python main.py
```

## Sample Output

```
--- Test Case 1 ---
=== Performance Comparison ===
LRU  → Hits: 3, Misses: 2, Hit Rate: 0.60
LFU  → Hits: 3, Misses: 2, Hit Rate: 0.60
FIFO → Hits: 4, Misses: 1, Hit Rate: 0.80
```

## Project Structure

- `cache.py`: Abstract base class for cache implementations
- `lru_cache.py`: LRU cache implementation
- `lfu_cache.py`: LFU cache implementation
- `fifo_cache.py`: FIFO cache implementation
- `simulator.py`: Simulation engine for running test cases
- `main.py`: Main script with test cases and comparisons

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Educational Value

This project demonstrates:
- Object-oriented design principles
- Algorithm implementation and analysis
- Performance benchmarking
- Cache replacement policy concepts

## Future Enhancements

- Add more cache algorithms (MRU, Random, etc.)
- Implement cache persistence
- Add visualization of cache states
- Support for concurrent access patterns