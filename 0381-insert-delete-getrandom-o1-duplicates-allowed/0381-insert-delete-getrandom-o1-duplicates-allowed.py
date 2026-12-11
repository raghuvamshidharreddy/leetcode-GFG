from collections import defaultdict
import random

class RandomizedCollection:

    def __init__(self):
        self.arr = []
        self.idx = defaultdict(set)   # value -> set of indices

    def insert(self, val: int) -> bool:
        present = len(self.idx[val]) > 0

        self.arr.append(val)
        self.idx[val].add(len(self.arr) - 1)

        return not present

    def remove(self, val: int) -> bool:
        if not self.idx[val]:
            return False

        remove_idx = self.idx[val].pop()
        last_val = self.arr[-1]

        # Move last element to remove_idx
        self.arr[remove_idx] = last_val

        # Update indices of last_val
        self.idx[last_val].add(remove_idx)
        self.idx[last_val].discard(len(self.arr) - 1)

        # Remove last element
        self.arr.pop()

        return True

    def getRandom(self) -> int:
        return random.choice(self.arr)