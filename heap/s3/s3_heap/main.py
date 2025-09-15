import sys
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

class MaxHeapLD(HeapWithLD):
    def push(self, x):
        super().push(-x)
    
    def delete(self, x):
        super().delete(-x)

    def pop(self):
        return -super().pop()
    
    def top(self):
        return -super().top()
    
    def top2(self):
        return -super().top2()

class PairMinHeapLD(HeapWithLD):
    pass

class PairMaxHeapLD(HeapWithLD):
    def push(self, pair):
        v, c = pair
        super().push((-v, c))
    
    def delete(self, pair):
        v, c = pair
        super().delete((-v, c))

    def pop(self):
        v, c = super().pop()
        return (-v, c)
    
    def top(self):
        v, c = super().top()
        return (-v, c)
    
def compute_answer(base, G_min_m1: PairMinHeapLD, G_max_m2: PairMaxHeapLD):
    (min1, c1) = G_min_m1.top()

    try:
        (min2, c2) = G_min_m1.top2()
    except IndexError:
        min2 = None

    try:
        (best2, b1) = G_max_m2.top()
    except IndexError:
        return base
    
    try:
        (second_best2, b2) = G_max_m2.top2()
    except IndexError:
        second_best2 = None

    if b1 != c1:
        cand = best2 - min1
    else:
        cand = max(
            (second_best2 - min1) if second_best2 is not None else float('-inf'),
            (best2 - min2) if min2 is not None else float('-inf')
        )
    
    return base + max(0, cand)

def main():
    N, C, Q = map(int, sys.stdin.readline().split())

    # init structures
    pens = [None]*(N+1)
    col_heaps = [MaxHeapLD() for _ in range(C+1)]
    m1 = [None]*(C+1)
    m2 = [None]*(C+1)
    G_min_m1 = PairMinHeapLD()
    G_max_m2 = PairMaxHeapLD()
    base = 0

    # read pens
    for i in range(N):
        c, p = map(int, sys.stdin.readline().split())
        pens[i+1] = (c, p)
        col_heaps[c].push(p)
    
    for c in range(1, C + 1):
        try:
            max1 = col_heaps[c].top()
        except IndexError:
            max1 = None
        try:
            max2 = col_heaps[c].top2()
        except IndexError:
            max2 = None
        
        if max1 is not None:
            base += max1
            m1[c] = max1
            G_min_m1.push((max1, c))

        if max2 is not None:
            m2[c] = max2
            G_max_m2.push((max2, c))

    print(compute_answer(base, G_min_m1, G_max_m2))

    for _ in range(Q):
        t, i, x = map(int, sys.stdin.readline().split())
        if t == 1: # color change
            # refresh old color related states
            (old_c, p) = pens[i]
            if m1[old_c] is not None:
                G_min_m1.delete((m1[old_c], old_c))
                base -= m1[old_c]
            if m2[old_c] is not None:
                G_max_m2.delete((m2[old_c], old_c))

            col_heaps[old_c].delete(p)
            m1[old_c] = col_heaps[old_c].top()
            try:
                m2[old_c] = col_heaps[old_c].top2()
            except IndexError:
                m2[old_c] = None
            if m1[old_c] is not None:
                G_min_m1.push((m1[old_c], old_c))
                base += m1[old_c]
            if m2[old_c] is not None:
                G_max_m2.push((m2[old_c], old_c))

            # refresh new color related states
            new_c = x
            pens[i] = (new_c, p)
            if m1[new_c] is not None:
                G_min_m1.delete((m1[new_c], new_c))
                base -= m1[new_c]
            if m2[new_c] is not None:
                G_max_m2.delete((m2[new_c], new_c))

            col_heaps[new_c].push(p)
            m1[new_c] = col_heaps[new_c].top()
            try:
                m2[new_c] = col_heaps[new_c].top2()
            except IndexError:
                m2[new_c] = None
            if m1[new_c] is not None:
                G_min_m1.push((m1[new_c], new_c))
                base += m1[new_c]
            if m2[new_c] is not None:
                G_max_m2.push((m2[new_c], new_c))

        else: # change prettiness
            new_p = x
            (c, old_p) = pens[i]
            if m1[c] is not None:
                G_min_m1.delete((m1[c], c))
                base -= m1[c]
            if m2[c] is not None:
                G_max_m2.delete((m2[c], c))

            pens[i] = (c, new_p)

            col_heaps[c].delete(old_p)
            col_heaps[c].push(new_p)
            m1[c] = col_heaps[c].top()
            try:
                m2[c] = col_heaps[c].top2()
            except IndexError:
                m2[c] = None
            if m1[c] is not None:
                G_min_m1.push((m1[c], c))
                base += m1[c]
            if m2[c] is not None:
                G_max_m2.push((m2[c], c))

        
        print(compute_answer(base, G_min_m1, G_max_m2))

if __name__ == "__main__":
    main()