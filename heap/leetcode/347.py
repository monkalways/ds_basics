from collections import Counter
from dataclasses import dataclass, field
from typing import List
import heapq

# Solution 1 with custom Frequency class
@dataclass
class Frequency:
    item: int
    count: int

class Solution1:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        top_k = heapq.nlargest(k, [Frequency(item, count) for item, count in freq.items()], key=lambda x: x.count)
        return [item for item in top_k]

# Solution 2
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        top_k = heapq.nlargest(k, [(item, count) for item, count in freq.items()], key=lambda x: x[1])
        return [x[0] for x in top_k]