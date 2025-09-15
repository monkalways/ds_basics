import sys
from dataclasses import dataclass
from typing import Optional, Generic, TypeVar, Tuple, Iterator

T = TypeVar("T")

# ------------------ AVL MULTISET ------------------

@dataclass
class _Node(Generic[T]):
    key: T
    cnt: int = 1           # multiplicity of this key
    left: Optional["_Node[T]"] = None
    right: Optional["_Node[T]"] = None
    height: int = 1
    size: int = 1          # total elements in subtree incl. multiplicities

def _h(n: Optional[_Node]) -> int:
    return n.height if n else 0

def _sz(n: Optional[_Node]) -> int:
    return n.size if n else 0

def _upd(n: _Node) -> None:
    n.height = max(_h(n.left), _h(n.right)) + 1
    n.size = _sz(n.left) + _sz(n.right) + n.cnt

def _bf(n: _Node) -> int:
    return _h(n.left) - _h(n.right)

def _rot_right(y: _Node[T]) -> _Node[T]:
    x = y.left
    T2 = x.right if x else None
    x.right = y
    y.left = T2
    _upd(y); _upd(x)
    return x

def _rot_left(x: _Node[T]) -> _Node[T]:
    y = x.right
    T2 = y.left if y else None
    y.left = x
    x.right = T2
    _upd(x); _upd(y)
    return y

def _rebalance(n: _Node[T]) -> _Node[T]:
    _upd(n)
    b = _bf(n)
    if b > 1:
        if _bf(n.left) < 0:
            n.left = _rot_left(n.left)
        return _rot_right(n)
    if b < -1:
        if _bf(n.right) > 0:
            n.right = _rot_right(n.right)
        return _rot_left(n)
    return n

class AVLMultiset(Generic[T]):
    def __init__(self):
        self._root: Optional[_Node[T]] = None

    def __len__(self) -> int:
        return _sz(self._root)

    # insert one occurrence
    def add(self, key: T) -> None:
        def _ins(n: Optional[_Node[T]], k: T) -> _Node[T]:
            if n is None:
                return _Node(k)
            if k < n.key:
                n.left = _ins(n.left, k)
            elif k > n.key:
                n.right = _ins(n.right, k)
            else:
                n.cnt += 1
                _upd(n)
                return n
            return _rebalance(n)
        self._root = _ins(self._root, key)

    # remove one occurrence; return True if removed
    def discard(self, key: T) -> bool:
        removed = False
        def _del(n: Optional[_Node[T]], k: T) -> Optional[_Node[T]]:
            nonlocal removed
            if n is None:
                return None
            if k < n.key:
                n.left = _del(n.left, k)
            elif k > n.key:
                n.right = _del(n.right, k)
            else:
                if n.cnt > 1:
                    n.cnt -= 1
                    _upd(n)
                    removed = True
                    return n
                removed = True
                # remove node
                if not n.left or not n.right:
                    return n.left or n.right
                # two children: replace with succ
                succ = n.right
                while succ.left:
                    succ = succ.left
                n.key, n.cnt = succ.key, succ.cnt
                # delete succ entirely (all its cnt already moved)
                def _del_min_with_key(n2: _Node[T], k2: T) -> Optional[_Node[T]]:
                    if n2 is None:
                        return None
                    if k2 < n2.key:
                        n2.left = _del_min_with_key(n2.left, k2)
                        return _rebalance(n2)
                    elif k2 > n2.key:
                        n2.right = _del_min_with_key(n2.right, k2)
                        return _rebalance(n2)
                    else:
                        # delete this node fully
                        return n2.right
                n.right = _del_min_with_key(n.right, n.key)
            return _rebalance(n)
        self._root = _del(self._root, key)
        return removed

    # smallest key (min)
    def first(self) -> T:
        if not self._root:
            raise IndexError("first from empty")
        n = self._root
        while n.left:
            n = n.left
        return n.key

    # remove and return smallest one occurrence
    def pop_first(self) -> T:
        if not self._root:
            raise IndexError("pop_first from empty")
        key = None
        def _pop(n: _Node[T]) -> Optional[_Node[T]]:
            nonlocal key
            if n.left:
                n.left = _pop(n.left)
                return _rebalance(n)
            # at leftmost
            key = n.key
            if n.cnt > 1:
                n.cnt -= 1
                _upd(n)
                return n
            return n.right
        self._root = _pop(self._root)
        return key  # type: ignore

    # second smallest key (peek) or raise
    def second(self) -> T:
        if len(self) <= 1:
            raise IndexError("second from size<=1")
        # simple & safe: pop min once, read next min, reinsert popped
        x = self.pop_first()
        try:
            y = self.first()
        finally:
            self.add(x)
        return y

class MaxMultiset(Generic[T]):
    # store negated comparable for numbers; for tuples, caller can map
    def __init__(self):
        self._s = AVLMultiset()

    def __len__(self): return len(self._s)
    def add(self, x: int): self._s.add(-x)
    def discard(self, x: int): return self._s.discard(-x)
    def top(self) -> int: return -self._s.first()
    def top2(self) -> int: return -self._s.second()

class PairMinMultiset(AVLMultiset[Tuple[int,int]]):
    pass

class PairMaxMultiset:
    # store as (-v, c) so min = max-by-v then min-by-c tie-break
    def __init__(self):
        self._s = AVLMultiset[Tuple[int,int]]()

    def __len__(self): return len(self._s)
    def add(self, pair: Tuple[int,int]):
        v, c = pair
        self._s.add((-v, c))
    def discard(self, pair: Tuple[int,int]):
        v, c = pair
        return self._s.discard((-v, c))
    def top(self) -> Tuple[int,int]:
        nv, c = self._s.first()
        return (-nv, c)
    def top2(self) -> Tuple[int,int]:
        nv, c = self._s.second()
        return (-nv, c)

# ------------------ PROBLEM LOGIC ------------------

def compute_answer(base: int, G_min_m1: PairMinMultiset, G_max_m2: PairMaxMultiset) -> int:
    # need at least one m1
    try:
        (min1, c1) = G_min_m1.first()
    except IndexError:
        return 0

    try:
        (min2, c2) = G_min_m1.second()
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
            (second_best2 - min1) if second_best2 is not None else float("-inf"),
            (best2 - min2) if min2 is not None else float("-inf")
        )
    return base + max(0, cand)

def main():
    input = sys.stdin.readline
    N, C, Q = map(int, input().split())

    pens = [None]*(N+1)            # (color, prettiness)
    col_sets = [MaxMultiset() for _ in range(C+1)]
    m1 = [None]*(C+1)              # top prettiness per color
    m2 = [None]*(C+1)              # second top prettiness per color
    G_min_m1 = PairMinMultiset()   # (m1[c], c), min over m1
    G_max_m2 = PairMaxMultiset()   # (m2[c], c), max over m2 (via (-v,c))
    base = 0

    # read initial pens
    for i in range(N):
        c, p = map(int, input().split())
        pens[i+1] = (c, p)
        col_sets[c].add(p)

    # initialize per-color stats
    for c in range(1, C+1):
        try:
            top1 = col_sets[c].top()
            m1[c] = top1
            base += top1
            G_min_m1.add((top1, c))
        except IndexError:
            m1[c] = None
        try:
            top2 = col_sets[c].top2()
            m2[c] = top2
            G_max_m2.add((top2, c))
        except IndexError:
            m2[c] = None

    print(compute_answer(base, G_min_m1, G_max_m2))

    def pull_color(c: int):
        nonlocal base
        if m1[c] is not None:
            G_min_m1.discard((m1[c], c))
            base -= m1[c]
        if m2[c] is not None:
            G_max_m2.discard((m2[c], c))

    def push_color(c: int):
        nonlocal base
        # recompute m1, m2 safely
        try:
            m1[c] = col_sets[c].top()
            base += m1[c]
            G_min_m1.add((m1[c], c))
        except IndexError:
            m1[c] = None
        try:
            m2[c] = col_sets[c].top2()
            G_max_m2.add((m2[c], c))
        except IndexError:
            m2[c] = None

    for _ in range(Q):
        t, i, x = map(int, input().split())
        if t == 1:
            # move pen i to color x
            old_c, p = pens[i]
            # pull old color
            pull_color(old_c)
            col_sets[old_c].discard(p)
            push_color(old_c)

            # push new color
            new_c = x
            pens[i] = (new_c, p)
            pull_color(new_c)
            col_sets[new_c].add(p)
            push_color(new_c)
        else:
            # change prettiness of pen i to x
            c, old_p = pens[i]
            new_p = x
            pull_color(c)
            col_sets[c].discard(old_p)
            col_sets[c].add(new_p)
            pens[i] = (c, new_p)
            push_color(c)

        print(compute_answer(base, G_min_m1, G_max_m2))

if __name__ == "__main__":
    main()
