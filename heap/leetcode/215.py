from typing import List
import heapq

class Solution:

    # O(N * log(N))
    def findKthLargest1(self, nums: List[int], k: int) -> int:
        heap = []
        # O(N * log(N))
        for i in range(len(nums)):
            heapq.heappush(heap, nums[i])
        
        # O((N - K) * log(N))
        for i in range(len(nums) - k):
            heapq.heappop(heap)
        
        return heapq.heappop(heap)
    
    # O((N-K) * log(N))
    def findKthLargest2(self, nums: List[int], k: int) -> int:

        # O(N)
        heapq.heapify(nums)
        
        # O((N - K) * log(N))
        for i in range(len(nums) - k):
            heapq.heappop(nums)
        
        return heapq.heappop(nums)
    
    # O(N * log(K))
    def findKthLargest3(self, nums: List[int], k: int) -> int:
        heap = []
        # O(N * log(K))
        for i in range(len(nums)):
            if len(heap) < k:
                heapq.heappush(heap, nums[i])
            elif nums[i] > heap[0]:
                heapq.heapreplace(heap, nums[i])
        return heap[0]