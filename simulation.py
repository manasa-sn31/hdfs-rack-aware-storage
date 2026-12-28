#!/usr/bin/env python3
"""Compare HDFS replica placement with and without rack awareness."""
import random

BLOCKS = 819_200          # 100 TB / 128 MB
RACKS, PER_RACK = 3, 8
NODES = range(RACKS * PER_RACK)


def rack(node):
    return node // PER_RACK


def without_awareness():
    """Three different DataNodes chosen at random."""
    return random.sample(NODES, 3)


def with_awareness():
    """1st random, 2nd on another rack, 3rd on the same rack as the 2nd."""
    first = random.choice(NODES)
    second = random.choice([n for n in NODES if rack(n) != rack(first)])
    third = random.choice([n for n in NODES
                           if rack(n) == rack(second) and n != second])
    return [first, second, third]


def run(name, place):
    one_rack = lost = transfers = 0
    for _ in range(BLOCKS):
        racks = [rack(n) for n in place()]
        if len(set(racks)) == 1:
            one_rack += 1
            if racks[0] == 0:          # Rack 1 destroyed
                lost += 1
        transfers += (racks[0] != racks[1]) + (racks[1] != racks[2])
    print(name)
    print(f"  Blocks with all 3 replicas in one rack: {one_rack:,} "
          f"({100 * one_rack / BLOCKS:.2f}%)")
    print(f"  Blocks lost if Rack 1 is destroyed:     {lost:,}")
    print(f"  Average inter-rack transfers per write: {transfers / BLOCKS:.2f}\n")


if __name__ == "__main__":
    random.seed(42)
    run("Without Rack Awareness", without_awareness)
    run("With Rack Awareness", with_awareness)
