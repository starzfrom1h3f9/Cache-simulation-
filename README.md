# Cache Simulator

Cache simulation with hit/miss statistics. The program implements Direct-Mapped, Set-Associative and Fully-Associative caches, runs memory access traces through them and compares miss rates under different replacement policies: LRU, FIFO and Random.

## Features

- Three cache organizations: Direct-Mapped, 4-Way Set-Associative, Fully-Associative
- Three replacement policies: LRU, FIFO, Random
- Five built-in access traces
- Output table with hits, misses and miss rate for every cache/policy combination

## Cache parameters

| Parameter | Value |
|-----------|-------|
| Block size | 16 bytes |
| Number of lines | 64 |
| Total capacity | 1 KB |

Both values can be changed with the `BLOCK_SIZE` and `CACHE_LINES` constants at the top of `cache_simulator.py`.

## Usage

Requires Python 3.6 or newer, with no external libraries.

```
python cache_simulator.py
```

The program runs every trace on every cache type with every policy and prints a table for each trace.

## Built-in traces

| Trace | Description |
|-------|-------------|
| Sequential | Reads an array of 4-byte elements one after another |
| Small loop | Loop over 512 bytes that fits in the cache, repeated 20 times |
| Conflict | Three addresses that map to the same line in a Direct-Mapped cache |
| Big loop | Loop over 80 blocks, slightly larger than the 64-line cache |
| Hot/Cold | 80% of accesses go to 32 hot blocks, 20% to the rest |

Note: the Random policy and the Hot/Cold trace use random numbers, so those results can differ slightly between runs.

## How it works

Each address is split into three parts:

- **offset**: the byte inside a block
- **index**: which set the block belongs to
- **tag**: identifies the block within its set

On a hit the block is already in the cache. On a miss the block is loaded, and if the set is full one block is evicted according to the policy:

- **LRU**: evicts the least recently used block
- **FIFO**: evicts the block that has been in the cache longest
- **Random**: evicts a random block
