from collections import Counter
import heapq


class HeapWithLD:
    def __init__(self):
        self._heap = []
        self._live = Counter()
        self._tomb = Counter()
        self._size = 0

    def _add_to_counter(self, counter, item):
        counter[item] += 1

    def _remove_from_counter(self, counter, item):
        if counter.get(item, 0) == 0:
            return
        
        counter[item] -= 1
        if counter[item] == 0:
            del counter[item]

    def _clean_top_heap(self):
        while self._heap:
            top = self._heap[0]
            if self._tomb.get(top, 0) > 0:
                heapq.heappop(self._heap)
                self._remove_from_counter(self._tomb, top)
            else:
                break

    def push(self, item):
        heapq.heappush(self._heap, item)
        self._live[item] += 1
        self._size += 1

    def delete(self, item):
        if self._live.get(item, 0) == 0:
            return False
        
        self._remove_from_counter(self._live, item)
        self._add_to_counter(self._tomb, item)
        self._size -= 1
        return True
    
    def pop(self):
        self._clean_top_heap()

        if not self._heap:
            raise IndexError('pop from empty heap')

        item = heapq.heappop(self._heap)
        self._remove_from_counter(self._live, item)
        self._size -= 1

        return item

    def top(self):
        self._clean_top_heap()

        if not self._heap:
            raise IndexError('top from empty heap')

        return self._heap[0]
    
    def top2(self):
        self._clean_top_heap()

        if not self._heap:
            raise IndexError('top2 from empty heap')

        if self._size == 1:
            raise IndexError('top2 from heap with only one item')
        
        top = heapq.heappop(self._heap)
        top2 = HeapWithLD.top(self)
        heapq.heappush(self._heap, top)

        return top2

    def __len__(self):
        return self._size



        