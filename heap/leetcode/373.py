import heapq
from typing import List
from dataclasses import dataclass, field

@dataclass(order=True)
class Pair:
    sort_index: int = field(init=False, repr=False)
    i: int
    j: int
    sum: int

    def __post_init__(self):
        self.sort_index = self.sum

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        result = []

        visited = set()

        heap = []

        heap.append(Pair(0, 0, nums1[0] + nums2[0]))
        result.append([nums1[0], nums2[0]])
        visited.add((0, 0))
        k -= 1

        while k > 0:
            top = heapq.heappop(heap)
            i, j = top.i, top.j
            result.append([nums1[i], nums2[j]])

            if i < len(nums1) - 1 and (i + 1, j) not in visited:
                heapq.heappush(heap, Pair(i + 1, j, nums1[i + 1] + nums2[j]))
                visited.add((i + 1, j))
            
            if j < len(nums2) - 1 and (i, j + 1) not in visited:
                heapq.heappush(heap, Pair(i, j + 1, nums1[i] + nums2[j + 1]))
                visited.add((i, j + 1))

            k -= 1

        return result
        